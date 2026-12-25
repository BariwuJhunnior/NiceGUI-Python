# NiceGUI Python Examples

A beginner-focused collection of small [NiceGUI](https://nicegui.io/) applications
written in Python. The examples demonstrate how to build and style user interfaces,
handle events, navigate routes, work with session data, call external APIs, and
cancel outdated asynchronous requests.

The repository is primarily a learning and experimentation project. Each script
contains explanatory comments so that readers can follow its structure and compare
different NiceGUI concepts.

## Repository Contents

| Example | Purpose | Concepts demonstrated |
| --- | --- | --- |
| [`examples/api requests/main.py`](examples/api%20requests/main.py) | Displays a random quote from ZenQuotes | Async HTTP requests, JSON responses, random selection, cards, labels, buttons, and click handlers |
| [`examples/authentication/main.py`](examples/authentication/main.py) | Demonstrates a basic login flow | FastAPI/Starlette middleware, NiceGUI pages, redirects, session storage, login/logout, notifications, and route protection |
| [`examples/search_as_you_type/main.py`](examples/search_as_you_type/main.py) | Searches TheCocktailDB while text is entered | Async HTTP requests, change events, task cancellation, dynamic UI updates, image grids, and result rendering |
| [`examples/tables/main.py`](examples/tables/main.py) | Displays locations in a table and opens a map for each location | Sub-pages, route parameters, tables, row-click events, links, and Leaflet maps |

## Project Structure

```text
NiceGUI-Python/
├── .gitignore
├── README.md
└── examples/
    ├── api requests/
    │   └── main.py
    ├── authentication/
    │   └── main.py
    ├── search_as_you_type/
    │   └── main.py
    └── tables/
        └── main.py
```

Virtual environments and generated Python cache files are excluded through
[`.gitignore`](.gitignore).

## Requirements

- Python 3.12 or newer is recommended. The repository's local environment used
  Python 3.14.3.
- A current NiceGUI installation
- HTTP client and framework packages used by the examples:
  - `nicegui`
  - `httpx2`
  - `fastapi`
  - `starlette`

The repository does **not** currently include a `requirements.txt`, `pyproject.toml`,
or other pinned dependency manifest. Before reproducing the setup on another
machine, install the packages used by the examples and pin them in a manifest that
matches the environment you want to support.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/BariwuJhunnior/NiceGUI-Python.git
cd NiceGUI-Python
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install the example dependencies

```bash
python -m pip install --upgrade pip
python -m pip install nicegui httpx2 fastapi starlette
```

Package and API availability may change over time. If an install or API request
fails, verify the package names and versions in the active environment and consult
the relevant package or service documentation.

### 4. Run an example

Run the script for the example you want to explore. For example:

```bash
python "examples/api requests/main.py"
```

Or run another example:

```bash
python examples/authentication/main.py
python examples/search_as_you_type/main.py
python examples/tables/main.py
```

NiceGUI normally starts a local web server and opens or provides a URL for the
application. Stop the server with `Ctrl+C` in the terminal.

## Example Guide

### API Requests

The API request example creates a NiceGUI card containing a label and button.
Pressing the button sends an asynchronous request to the ZenQuotes API, parses the
JSON response, randomly chooses a quote, and updates the label with the quote and
author.

Useful concepts to inspect:

- `async def` event handlers
- `await` and async context managers
- `response.json()`
- NiceGUI element references
- Button `on_click` callbacks

The ZenQuotes service is external and requires internet access. Availability, rate
limits, and response formats are controlled by the service.

### Authentication

The authentication example combines NiceGUI and FastAPI/Starlette middleware.
Unauthenticated requests are redirected to `/login`, while unrestricted internal
and login routes remain accessible.

It includes demonstration users:

| Username | Password |
| --- | --- |
| `user1` | `pass1` |
| `user3` | `pass2` |

> **This is a learning demonstration, not a production authentication system.**
> Passwords are stored in plain text, and `dfkasldkfasldfjsldjkf` is a hard-coded
> example session secret. A real application should use properly hashed password
> storage, a strong secret managed through an environment or secret manager, secure
> session/cookie configuration, CSRF protections where appropriate, and a reviewed
> authentication design.

### Search As You Type

The search example sends a request to TheCocktailDB whenever the input changes.
When a new request begins, the previous active request task is cancelled to avoid
displaying stale or out-of-order results.

Useful concepts to inspect:

- NiceGUI input change events
- Shared async HTTP clients
- `asyncio.Task`
- Cancelling superseded tasks
- `asyncio.CancelledError`
- Conditional rendering from API data

The TheCocktailDB service is external and requires internet access.

### Tables

The tables example demonstrates NiceGUI sub-pages and route parameters. A table
contains city names and coordinates. Clicking a row navigates to a map route using
the selected row's latitude and longitude.

Useful concepts to inspect:

- `ui.sub_pages`
- Route parameters
- Tables and row-click events
- Dynamic navigation
- Leaflet maps
- Links

## Development Notes

- Scripts are intended to be run from the repository root or from their example
  directory. Relative imports are not used.
- Folder names containing spaces, such as `api requests`, should be quoted in a
  shell when used as a path.
- The repository does not currently contain automated tests.
- Example comments are written as learning aids, but comments may describe intent
  and should be checked against the corresponding code when APIs change.
- Generated virtual environments, Python caches, environment secrets, build output,
  editor files, and common local data files are ignored according to `.gitignore`.

## Security and External Services

Do not place real credentials or API keys in example source files. Use a local
environment or secret-management approach and keep secret files out of Git.

The API examples depend on third-party services:

- ZenQuotes: <https://zenquotes.io/>
- TheCocktailDB: <https://www.thecocktaildb.com/>

These services have their own terms, availability policies, and possible rate
limits. Confirm current usage requirements before relying on them.

## Contributing

Contributions that add clear, beginner-friendly examples are welcome. When adding
an example:

1. Keep the example focused on a single concept or small set of related concepts.
2. Add comments that explain why code is used, not just what it does.
3. Avoid adding real credentials or secrets.
4. Update this README with the new example and any required dependencies.
5. Prefer a dependency manifest for any reproducible setup.

## License

No license file is currently included in this repository. If you plan to use,
modify, or redistribute the project, confirm the intended license with the
repository owner.
