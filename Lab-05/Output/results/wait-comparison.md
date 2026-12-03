# Implicit vs Explicit Wait – Observed Behaviour

| Wait type | Element | Time observed |
|-----------|---------|---------------|
| Implicit (10 s global) | `enableAfter` | 0.02 s |
| Explicit (`element_to_be_clickable`, 15 s) | `colorChange` | 0.04 s |

- The **implicit wait** only polls until an element *exists in the DOM*. `enableAfter` is present
  immediately (it is just disabled for 5 s), so `find_element` returned at once.
- The **explicit wait** checks a *specific condition* (clickable / visible). It is more precise
  and is the preferred approach for dynamic elements.
- `colorChange` is already clickable when the page loads (only its colour changes later), so the
  explicit wait also returned almost instantly. To see a real delay, wait on `enableAfter`
  with `element_to_be_clickable` (about 5 s) or `visibleAfter` with
  `visibility_of_element_located`.
- As the lab manual notes, avoid mixing implicit and explicit waits in the same test.
