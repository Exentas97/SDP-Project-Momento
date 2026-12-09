# Momento — a digital memory keeper

A Python desktop app for keeping memories, built with **CustomTkinter** (GUI),
**SQLite** (SQL database) and **object-oriented** design.

> This is a progress version (about 40% of the project). See
> [Done so far](#done-so-far) and [Planned next](#planned-next).
>
> How the code works: [Code guide](docs/CODE_GUIDE.md).

---

## What you need

- **Python 3.10 or newer**
- An internet connection the first time (to install the two libraries:
  `customtkinter` and `pillow`)

---

## Run on Windows

### 1. Install Python (skip if you have it)

1. Download Python from <https://www.python.org/downloads/>.
2. Run the installer and **tick "Add python.exe to PATH"** at the bottom of the
   first screen, then click **Install Now**.
3. Check it worked: open **PowerShell** and type

   ```powershell
   python --version
   ```

   It should print `Python 3.10` or newer.

### 2. Download Momento

Either:

- On this GitHub page click **Code → Download ZIP**, then right-click the ZIP
  and choose **Extract All**, or
- with Git installed:

  ```powershell
  git clone https://github.com/Exentas97/SDP-Project-Momento.git
  ```

### 3. Start it

Open the `SDP-Project-Momento` folder and **double-click `run_windows.bat`**.

The first start takes a minute: it creates a virtual environment (`.venv`) and
installs the libraries. After that it opens straight away.

**Want sample data?** Open PowerShell in the folder and run:

```powershell
.\run_windows.bat --demo
```

Then log in with username **`demo`** and password **`demo1234`**.

<details>
<summary>Prefer to type the commands yourself?</summary>

```powershell
cd SDP-Project-Momento
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python seed.py      # optional: demo account demo / demo1234
python main.py
```

If PowerShell says *running scripts is disabled*, run this once and try again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

</details>

---

## Run on Linux

### 1. Install Python, Tkinter and venv

Python is usually already there, but the GUI library (Tkinter) and `venv` often
are not. Install them for your distribution:

| Distribution | Command |
|---|---|
| Ubuntu / Debian / Mint | `sudo apt install python3 python3-tk python3-venv git` |
| Fedora | `sudo dnf install python3 python3-tkinter git` |
| Arch / Manjaro | `sudo pacman -S python tk git` |

Check the version:

```bash
python3 --version
```

### 2. Download Momento

```bash
git clone https://github.com/Exentas97/SDP-Project-Momento.git
cd SDP-Project-Momento
```

(Or use **Code → Download ZIP** on this page and unzip it.)

### 3. Start it

```bash
bash run_linux.sh --demo
```

`--demo` adds the demo account the first time (log in with **`demo`** /
**`demo1234`**). Next time just run:

```bash
bash run_linux.sh
```

The script checks your Python version and Tkinter, tells you what to install if
something is missing, creates a virtual environment (`.venv-linux`) and starts
the app.

<details>
<summary>Prefer to type the commands yourself?</summary>

```bash
python3 -m venv .venv-linux
source .venv-linux/bin/activate
pip install -r requirements.txt
python seed.py      # optional: demo account demo / demo1234
python main.py
```

</details>

---

## Using Momento

1. **Register** a new account (or log in as `demo` / `demo1234`).
2. Click **+ New memory**, fill in the title, date (`YYYY-MM-DD`), mood,
   location and story, then **Save memory**.
3. Your memories appear on **Home**, newest first. Click one to read it.
4. **Log out** is at the bottom of the left menu.

Your data is saved in `data/momento.db` inside the project folder. It is created
automatically on the first run.

---

## Run the tests

From the project folder, with the virtual environment active:

```bash
python -m unittest discover -s tests -t .
```

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `python` is not recognized (Windows) | Reinstall Python and tick **Add python.exe to PATH**, then open a new PowerShell window. |
| `No module named tkinter` (Linux) | Install Tkinter with the command for your distribution above. |
| `ensurepip is not available` (Linux) | Install the venv package, e.g. `sudo apt install python3-venv`. |
| `No module named customtkinter` | The virtual environment isn't active. Use the run script, or activate `.venv` first. |
| Want to start fresh | Close the app and delete the `data` folder. |

---

## Done so far

- Project structure in layers: views → services → repositories → database
- Full database design (7 tables, see `momento/database/schema.sql`)
- Register and log in (passwords hashed with PBKDF2 + salt)
- Add a memory: title, date, mood, location, story (with validation)
- Home: list of your memories, newest first
- View one memory
- Unit tests for accounts and memories

## Planned next

Edit and delete memories, photos, tags, timeline, albums, search, favorites,
time capsule, settings (dark mode, password), backup and restore.

---

## Project structure

```
main.py                  start the app
seed.py                  demo data
run_windows.bat          one-click start on Windows
run_linux.sh             one-command start on Linux
momento/
  config.py              paths, colours, fonts
  core.py                builds database, repositories, services
  app.py                 MomentoApp (main window, navigation)
  database/              Database class + schema.sql
  models/                User, Memory
  repositories/          BaseRepository (abstract), UserRepository, MemoryRepository
  services/              AuthService, MemoryService
  views/                 Login, Register, Home, New memory, Memory detail
  widgets/               Sidebar, MemoryRow, MoodChip, FormField, buttons
tests/                   unittest tests
docs/CODE_GUIDE.md       how the code works
```

## OOP so far

| Concept | Where |
|---|---|
| Encapsulation | `Database` hides its connection (`_conn`); `User` keeps `_password_hash` and `_salt` private |
| Inheritance | screens extend `BaseView(ctk.CTkFrame)`; `LoginView`/`RegisterView` extend `AuthView`; repositories extend `BaseRepository`; `MoodChip` extends `Chip` |
| Polymorphism | `app.show_view()` calls `view.refresh()` on any screen |
| Abstraction | `BaseRepository` is an abstract class (`abc.ABC`) |
