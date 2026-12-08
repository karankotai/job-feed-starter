# NOTES

**What broke:** 
`min_years` function was picking up the bigger number from experience; 
`normalize_city` function was not checking with the correct case("Pune" vs "pune", "bangalore" vs "Bangalore");

**What changed:** 
`min_years` now takes the lowest number (0–1 yr = fresher);
`dedupe`/`normalize_city` are case- and alias-insensitive; 
**Added:**
`search(jobs, city, role_contains, fresher_only)` returning newest-first, exposed as `GET /jobs?city=..&q=..` in Flask (plus a `GET /` route); 
`gunicorn` + `render.yml` for Render;.