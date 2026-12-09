# Momento code guide

A short guide to how the code works. It covers the current progress version.

| Done | Next |
|---|---|
| Register and login · Add a memory · Home list · View a memory · Full database design · 12 tests | Edit and delete · Photos · Tags and albums · Timeline and search · Settings and dark mode · Backup |

---

## 1. The big idea: 4 layers

```
Views  ──▶  Services  ──▶  Repositories  ──▶  Database
(screens)   (rules)        (SQL)              (SQLite file)
```

Each layer only talks to the next one. Screens never write SQL.

This keeps the GUI and the database separate. It is easier to test, and new
features can be added without breaking old ones.

---

## 2. What happens when you click "Save memory"

1. **Screen** `MemoryFormView.save()` reads the form.
2. **Service** `MemoryService.create_memory()` checks it. No title or a wrong
   date → red error under the field.
3. **Repository** `MemoryRepository.add()` runs `INSERT INTO memories ...`
4. **Database** saves it to `data/momento.db`.
5. **Screen** opens the new memory.

Login works the same way: `LoginView` → `AuthService.login()` →
`UserRepository` → database.

---

## 3. The main files

| File | Job |
|---|---|
| `main.py` | Starts the app |
| `momento/app.py` | Main window, switches screens |
| `momento/core.py` | Creates the database, repositories and services |
| `momento/views/` | 5 screens: Login, Register, Home, New memory, Memory detail |
| `momento/services/` | Rules for accounts and memories |
| `momento/repositories/` | All SQL queries |
| `momento/models/` | `User` and `Memory` classes |
| `momento/database/schema.sql` | The 7 tables |
| `tests/` | 12 automatic tests |

---

## 4. Database

- **SQLite**: comes with Python, one file, no server needed.
- **7 tables designed**, 2 used now: `users` and `memories`. The other 5 are
  for photos, tags and albums.
- **One-to-many**: one user has many memories (`memories.user_id` →
  `users.id`).
- **Primary key** = unique id of a row. **Foreign key** = a column that points
  to another table's id.
- **ON DELETE CASCADE**: delete a user and their memories are deleted too.

---

## 5. OOP

| Concept | Example in the code |
|---|---|
| **Encapsulation** | `User` hides `_password_hash`; you can only call `check_password()` |
| **Inheritance** | Every screen extends `BaseView`; `LoginView` extends `AuthView` |
| **Polymorphism** | `view.refresh()` does something different on each screen |
| **Abstraction** | `BaseRepository` is an abstract class: every repository must have get, add, update, delete |

Where to look: `momento/models/user.py`, `momento/views/base_view.py`,
`momento/repositories/base.py`.

---

## 6. Security

- **Passwords are hashed** with a random salt (PBKDF2). The real password is
  never saved.
- **No SQL injection**: every value goes in as a `?` parameter, never pasted
  into the SQL.
- **Users only see their own memories**: the list uses `WHERE user_id = ?`,
  and a memory only opens for its owner.

---

## 7. Try it

1. Register a new user. Then log in with a wrong password to see the error.
2. Log in as `demo` / `demo1234` (after running `python seed.py`). Look at the
   Home list.
3. New memory: leave the title empty and Save to see the red error. Fill it
   in and Save.
4. The grey "Coming soon" items in the menu are the planned features.
5. Run the tests:

   ```bash
   python -m unittest discover -s tests -t .
   ```
