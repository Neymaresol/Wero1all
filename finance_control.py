"""WERO financial control plane: realized cash accounting and reinvestment policy.
No bank transfer, payment, or affiliate commission is inferred or executed here.
"""
import os, sqlite3, secrets
from datetime import datetime, timezone
from fastapi import APIRouter, HTTPException, Header, Request

router = APIRouter()
DB_PATH = os.getenv("DB_PATH", "/app/data/wero1.db")
ADMIN_TOKEN = os.getenv("WERO_ADMIN_TOKEN", "")

def _now():
    return datetime.now(timezone.utc).isoformat()

def _db():
    folder = os.path.dirname(os.path.abspath(DB_PATH))
    os.makedirs(folder, exist_ok=True)
    c = sqlite3.connect(DB_PATH, timeout=15)
    c.row_factory = sqlite3.Row
    c.execute("PRAGMA busy_timeout=15000")
    c.execute("""CREATE TABLE IF NOT EXISTS finance_settings(
        id INTEGER PRIMARY KEY CHECK(id=1),
        reinvest_percent REAL NOT NULL DEFAULT 100,
        withdrawal_policy TEXT NOT NULL DEFAULT 'manual_authorization',
        updated_at TEXT NOT NULL
    )""")
    c.execute("""INSERT OR IGNORE INTO finance_settings(id,reinvest_percent,withdrawal_policy,updated_at)
        VALUES(1,100,'manual_authorization',?)""", (_now(),))
    c.execute("""CREATE TABLE IF NOT EXISTS finance_entries(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        entry_type TEXT NOT NULL CHECK(entry_type IN ('commission_received','refund','expense')),
        amount REAL NOT NULL CHECK(amount > 0),
        currency TEXT NOT NULL DEFAULT 'BRL',
        provider TEXT,
        external_ref TEXT NOT NULL UNIQUE,
        category TEXT NOT NULL DEFAULT '',
        description TEXT NOT NULL DEFAULT '',
        occurred_at TEXT NOT NULL,
        created_at TEXT NOT NULL
    )""")
    c.execute("""CREATE TABLE IF NOT EXISTS finance_withdrawals(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        amount REAL NOT NULL CHECK(amount > 0),
        currency TEXT NOT NULL DEFAULT 'BRL',
        reason TEXT NOT NULL,
        status TEXT NOT NULL DEFAULT 'PENDING' CHECK(status IN ('PENDING','AUTHORIZED_FOR_MANUAL_PAYOUT','REJECTED')),
        requested_at TEXT NOT NULL,
        reviewed_at TEXT,
        review_note TEXT
    )""")
    # Immutable accounting evidence: corrections are compensating entries, never edits/deletes.
    c.execute("""CREATE TRIGGER IF NOT EXISTS finance_entries_no_update
        BEFORE UPDATE ON finance_entries BEGIN SELECT RAISE(ABORT,'finance ledger is append-only'); END""")
    c.execute("""CREATE TRIGGER IF NOT EXISTS finance_entries_no_delete
        BEFORE DELETE ON finance_entries BEGIN SELECT RAISE(ABORT,'finance ledger is append-only'); END""")
    c.commit()
    return c

def _admin(auth):
    if not ADMIN_TOKEN:
        raise HTTPException(503, "WERO_ADMIN_TOKEN not configured")
    token = (auth or "").removeprefix("Bearer ").strip()
    if not secrets.compare_digest(token, ADMIN_TOKEN):
        raise HTTPException(401, "invalid admin token")

def _summary(c):
    totals = c.execute("""SELECT
        COALESCE(SUM(CASE WHEN entry_type='commission_received' THEN amount ELSE 0 END),0) commissions_received,
        COALESCE(SUM(CASE WHEN entry_type='refund' THEN amount ELSE 0 END),0) refunds,
        COALESCE(SUM(CASE WHEN entry_type='expense' THEN amount ELSE 0 END),0) expenses
        FROM finance_entries WHERE currency='BRL'""").fetchone()
    settings = c.execute("SELECT reinvest_percent,withdrawal_policy FROM finance_settings WHERE id=1").fetchone()
    pending = c.execute("SELECT COALESCE(SUM(amount),0) amount FROM finance_withdrawals WHERE status='PENDING'").fetchone()["amount"]
    authorized = c.execute("SELECT COALESCE(SUM(amount),0) amount FROM finance_withdrawals WHERE status='AUTHORIZED_FOR_MANUAL_PAYOUT'").fetchone()["amount"]
    commissions = round(float(totals["commissions_received"]), 2)
    refunds = round(float(totals["refunds"]), 2)
    expenses = round(float(totals["expenses"]), 2)
    net = round(commissions - refunds - expenses, 2)
    reinvest = round(max(net, 0) * float(settings["reinvest_percent"]) / 100, 2)
    return {
        "currency": "BRL",
        "commissions_received": commissions,
        "refunds": refunds,
        "operating_expenses": expenses,
        "realized_net_profit": net,
        "reinvestment_percent": float(settings["reinvest_percent"]),
        "reinvestment_allocation": reinvest,
        "withdrawal_policy": settings["withdrawal_policy"],
        "pending_withdrawal_requests": round(float(pending), 2),
        "authorized_for_manual_payout": round(float(authorized), 2),
        "available_for_automatic_withdrawal": 0,
        "cash_balance_before_external_bank_reconciliation": round(commissions - refunds - expenses, 2),
        "accounting_note": "Only admin-recorded, partner-confirmed commissions and evidenced expenses count. Allocation is an internal earmark, not an executed investment or bank transfer."
    }

@router.get("/api/finance/settings")
def finance_settings():
    c = _db()
    try:
        row = c.execute("SELECT reinvest_percent,withdrawal_policy,updated_at FROM finance_settings WHERE id=1").fetchone()
        return {"reinvestment_percent": row["reinvest_percent"], "withdrawal_policy": row["withdrawal_policy"],
                "settings_updated_at": row["updated_at"], "editable_by_admin_only": True}
    finally:
        c.close()

@router.get("/api/finance/summary")
def finance_summary():
    c = _db()
    try:
        return _summary(c)
    finally:
        c.close()

@router.get("/api/finance/entries")
def finance_entries(limit: int = 100):
    if limit < 1 or limit > 500:
        raise HTTPException(400, "limit must be between 1 and 500")
    c = _db()
    try:
        rows = c.execute("""SELECT id,entry_type,amount,currency,provider,external_ref,category,description,occurred_at,created_at
            FROM finance_entries ORDER BY id DESC LIMIT ?""", (limit,)).fetchall()
        return {"entries": [dict(r) for r in rows], "append_only": True}
    finally:
        c.close()

@router.post("/api/finance/entries")
async def add_finance_entry(request: Request, authorization: str | None = Header(default=None)):
    _admin(authorization)
    p = await request.json()
    if not isinstance(p, dict):
        raise HTTPException(400, "JSON object required")
    kind = str(p.get("entry_type", "")).strip()
    if kind not in {"commission_received", "refund", "expense"}:
        raise HTTPException(400, "entry_type must be commission_received, refund, or expense")
    try:
        amount = round(float(p.get("amount")), 2)
    except (TypeError, ValueError):
        raise HTTPException(400, "valid amount required")
    if amount <= 0:
        raise HTTPException(400, "amount must be greater than zero")
    currency = str(p.get("currency", "BRL")).upper()
    if currency != "BRL":
        raise HTTPException(400, "only BRL is enabled until multi-currency reconciliation is implemented")
    external_ref = str(p.get("external_ref", "")).strip()
    description = str(p.get("description", "")).strip()
    if not external_ref or not description:
        raise HTTPException(400, "external_ref and description are required")
    provider = str(p.get("provider", "")).strip() or None
    if kind == "commission_received":
        if not provider or p.get("provider_confirmed") is not True:
            raise HTTPException(422, "commission must be explicitly marked provider_confirmed and include provider")
    occurred_at = str(p.get("occurred_at", _now()))
    c = _db()
    try:
        c.execute("""INSERT INTO finance_entries(entry_type,amount,currency,provider,external_ref,category,description,occurred_at,created_at)
            VALUES(?,?,?,?,?,?,?,?,?)""",
            (kind, amount, currency, provider, external_ref, str(p.get("category", "")).strip(), description, occurred_at, _now()))
        c.commit()
        row = c.execute("SELECT * FROM finance_entries WHERE external_ref=?", (external_ref,)).fetchone()
        return {"accepted": True, "entry": dict(row), "financial_summary": _summary(c)}
    except sqlite3.IntegrityError:
        raise HTTPException(409, "external_ref already exists; duplicate financial entry rejected")
    finally:
        c.close()

@router.post("/api/finance/withdrawals")
async def request_withdrawal(request: Request, authorization: str | None = Header(default=None)):
    _admin(authorization)
    p = await request.json()
    try:
        amount = round(float(p.get("amount")), 2)
    except (TypeError, ValueError, AttributeError):
        raise HTTPException(400, "valid amount required")
    reason = str(p.get("reason", "")).strip()
    if amount <= 0 or not reason:
        raise HTTPException(400, "positive amount and reason required")
    c = _db()
    try:
        cur = c.execute("""INSERT INTO finance_withdrawals(amount,currency,reason,status,requested_at)
            VALUES(?,'BRL',?,'PENDING',?)""", (amount, reason, _now()))
        c.commit()
        return {"accepted": True, "withdrawal_id": cur.lastrowid, "status": "PENDING",
                "note": "No transfer was made. Explicit review and authorization are required."}
    finally:
        c.close()

@router.post("/api/finance/withdrawals/{withdrawal_id}/authorize")
async def authorize_withdrawal(withdrawal_id: int, request: Request, authorization: str | None = Header(default=None)):
    _admin(authorization)
    p = await request.json()
    note = str(p.get("note", "")).strip() if isinstance(p, dict) else ""
    if not note:
        raise HTTPException(400, "authorization note required")
    c = _db()
    try:
        cur = c.execute("""UPDATE finance_withdrawals SET status='AUTHORIZED_FOR_MANUAL_PAYOUT',
            reviewed_at=?,review_note=? WHERE id=? AND status='PENDING'""", (_now(), note, withdrawal_id))
        if cur.rowcount != 1:
            raise HTTPException(409, "withdrawal not found or not pending")
        c.commit()
        return {"authorized": True, "withdrawal_id": withdrawal_id,
                "status": "AUTHORIZED_FOR_MANUAL_PAYOUT",
                "note": "Authorization recorded only; no bank/payment transfer is executed by WERO."}
    finally:
        c.close()

@router.get("/api/finance/withdrawals")
def list_withdrawals():
    c = _db()
    try:
        rows = c.execute("""SELECT id,amount,currency,reason,status,requested_at,reviewed_at,review_note
            FROM finance_withdrawals ORDER BY id DESC LIMIT 100""").fetchall()
        return {"withdrawals": [dict(r) for r in rows]}
    finally:
        c.close()
