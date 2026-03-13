# Lab 01 — Port Scanner: Hints

> Try the lab on your own first. Use these hints only if you get stuck.

---

## Hint 1 – Using `socket.connect_ex`

`connect_ex` returns an error code instead of raising an exception:

```python
result = sock.connect_ex((host, port))
if result == 0:
    # port is open
```

---

## Hint 2 – Parsing port ranges

A simple way to parse `1-1024`:

```python
start_str, end_str = port_range.split('-')
start = int(start_str)
end = int(end_str)
```

Then loop from `start` to `end` (inclusive).

---

## Hint 3 – Avoid hanging forever

Set a timeout on your socket:

```python
sock.settimeout(timeout)
```

A small value like `1.0` second is usually enough for local tests.

---

## Hint 4 – Banner grabbing

After a successful connection, try:

```python
data = sock.recv(1024)
banner = data.decode(errors="ignore").strip()
```

Not all services send banners; handle timeout or empty responses gracefully.
