"""Page through the rows a caller may see, oldest first."""

PAGE_SIZE = 3


def visible_rows(snapshot, caller_scope):
    """Rows of the snapshot the caller may see, ordered by (created_at, id)."""
    rows = [row for row in snapshot["rows"] if caller_scope in row["scopes"]]
    return sorted(rows, key=lambda row: (row["created_at"], row["id"]))


def fetch(snapshot, caller_scope, limit):
    """At most ``limit`` visible rows, in order."""
    return visible_rows(snapshot, caller_scope)[:limit]


def list_page(snapshot, caller_scope, page_size=PAGE_SIZE):
    """The first page of visible rows and whether more rows follow it."""
    rows = fetch(snapshot, caller_scope, limit=page_size + 1)
    if len(rows) > page_size:
        has_more = True
        rows = rows[:page_size]
    else:
        has_more = False
    return {"items": [row["id"] for row in rows], "has_more": has_more}
# p6 approval proof: commit C
# p6 approval proof: commit D
