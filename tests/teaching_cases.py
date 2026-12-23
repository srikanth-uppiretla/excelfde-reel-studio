"""Executable checks for the illustrative fixtures. No network or AI calls."""

import sqlite3, json
from pathlib import Path

late = lambda now, due, state: now > due and state != "Delivered"
assert (
    late(961, 960, "In transit")
    and not late(961, 960, "Delivered")
    and not late(960, 960, "In transit")
)
stock = lambda qty: "Available" if qty else "Sold out"
assert [stock(i) for i in [0, 3]] == ["Sold out", "Available"]
db = sqlite3.connect(":memory:")
db.execute("create table desks(id text primary key,free int)")
db.executemany("insert into desks values(?,?)", [(f"B{i}", int(i == 4)) for i in range(1, 5)])


def api(path):
    if path != "/desks/B4":
        return 404, None
    return 200, db.execute("SELECT free FROM desks WHERE id=?", ("B4",)).fetchone()[0]


assert api("/desk/B4") == (404, None) and api("/desks/B4") == (200, 1)
ids = db.execute("SELECT id FROM desks WHERE free = 1;").fetchall()
assert ids == [("B4",)]
total, used = 4, 3
free = total - used
assert free == 1
db.execute("update desks set free=0 where id='B4'")
assert api("/desks/B4") == (200, 0)
queue = set()


def post(order):
    if order in queue:
        return "No copy"
    queue.add(order)
    return "Added"


assert post("A17") == "Added" and post("A17") == "No copy" and len(queue) == 1


def retrieve(role, doc, online=True):
    if role != "Employee" or doc != "Staff guide":
        return "Blocked"
    if not online:
        return "No reply"
    return "Use the HR portal.", "Staff guide • § 2"


assert (
    retrieve("Guest", "Staff guide") == "Blocked" and retrieve("Employee", "Payroll") == "Blocked"
)
assert retrieve("Employee", "Staff guide", False) == "No reply"
assert retrieve("Employee", "Staff guide")[0] == "Use the HR portal."
used = total = 4
assert not (used > total) and used >= total
out = dict(
    parcel="Overdue",
    stock=[stock(i) for i in [0, 3]],
    desks=ids,
    queue=list(queue),
    leave=retrieve("Employee", "Staff guide"),
    room=["Full" if k >= 4 else "Space" for k in (3, 4)],
)
print(out)
