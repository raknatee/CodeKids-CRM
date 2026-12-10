# Backend conventions

- Collection classes own direct database operations. Give reads, inserts, updates, and deletes named methods focused on persistence.
- Handlers own business rules and coordinate collection calls. Keep related steps together in the handler and extract a helper when it improves readability.
- Follow the cookie session example in [the handler](backend/container/src/codekids_crm_backend/cookie_session/cookie_session_handler.py) and [the collection](backend/container/src/codekids_crm_backend/cookie_session/db/cookie_session_collection.py). `CookieSessionHandler.create_cookie_session` generates and hashes the token, calls `CookieSessionCollection.add_cookie_session_doc` to insert the document, and returns the session details.
