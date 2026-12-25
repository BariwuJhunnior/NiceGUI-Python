"""This is just a simple authentication example.

Please see the `OAuth2 example at FastAPI <https://fastapi.tiangolo.com/tutorial/security/simple-oauth2/>`_  or
use the great `Authlib package <https://docs.authlib.org/en/v0.13/client/starlette.html#using-fastapi>`_ to implement a real authentication system.
Here we just demonstrate the NiceGUI integration.
"""

# FastAPI's Request object gives middleware information about an incoming browser request.
# RedirectResponse sends the browser to another URL.
from fastapi import Request
from fastapi.responses import RedirectResponse

# BaseHTTPMiddleware provides a convenient Starlette/FastAPI class for request middleware.
from starlette.middleware.base import BaseHTTPMiddleware

# "app" configures the FastAPI/NiceGUI server, while "ui" creates page elements.
from nicegui import app, ui

# This tiny in-memory dictionary is for demonstration only.
# In a real application, passwords should be hashed and stored securely.
passwords = {'user1': 'pass1', 'user3': 'pass2'}

# Top-level static routes such as /favicon.ico must be unrestricted.
# /login must also be unrestricted, or users could be redirected forever instead of signing in.
unrestricted_page_routes = {'/favicon.ico', '/login'}

# @app.add_middleware registers this class as middleware for the application.
# Middleware runs around requests and can allow or reject them before page code executes.
@app.add_middleware
class AuthMiddleware(BaseHTTPMiddleware):
    """This middleware restricts access to all NiceGUI pages
    
    It redirects the user to the login page if they are not authenticated."""

    async def dispatch(self, request: Request, call_next):
        # request.url.path identifies the route requested by the browser.
        path = request.url.path
        # Allow authenticated users, unrestricted routes, and NiceGUI's internal routes.
        # app.storage.user is session storage for the current browser user.
        if app.storage.user.get('authenticated') or path in unrestricted_page_routes or path.startswith('/_nicegui'):
            return await call_next(request)

        # Redirect unauthenticated users to login and preserve the requested path.
        return RedirectResponse(f'/login?redirect_to={path}')

    # @ui.page registers a function as the content for a URL.
    @ui.page('/')
    def main_page() -> None:
        # Nested functions are local helpers that can be used by this page.
        def logout() -> None:
            # Clear the current user's stored login data and navigate to the login page.
            app.storage.user.clear()
            ui.navigate.to('/login')

        # ui.column stacks its child elements vertically.
        # These CSS classes center the column and its items.
        with ui.column().classes('absolute-center items-center'):
            ui.label(f"Hello {app.storage.user["username"]}!").classes('text-2xl')
            ui.button(on_click=logout, icon='logout').props('outline round')

    @ui.page('/subpage')
    def test_page() -> None:
        # This simple page has only one text label.
        ui.label('This is a sub page.')

    @ui.page('/login')
    def login(redirect_to: str='/') -> RedirectResponse | None:
        # If the browser is already authenticated, send it straight to the main page.
        if app.storage.user.get('authenticated'):
            return RedirectResponse('/')

        def try_login() -> None:
            # Look up the entered username and compare its stored password.
            if passwords.get(username.value) == password.value:
                # update changes/creates values in this user's session storage.
                app.storage.user.update(username=username.value, authenticated=True)
                ui.navigate.to(redirect_to)
            else:
                # Notify creates a temporary negative-status message in the browser.
                ui.notify('Wrong username or password', color='negative')

        # A card groups and styles the login controls.
        with ui.card().classes('absolute-center items-stretch'):
            # ui.input creates a text field; Enter moves focus to the password field.
            username = ui.input('Username').props('autofocus').on('keydown.enter', lambda: password.run_method('focus'))
            # password=True hides typed characters and the toggle button allows showing them.
            password = ui.input('Password', password=True, password_toggle_button=True).on('keydown.enter', try_login)
            # on_click calls try_login when the button is pressed.
            ui.button('Log in', on_click=try_login)

        return None

# __name__ is special: on the main process or NiceGUI multiprocess entry point,
# run the application. storage_secret signs and protects session storage data.
if __name__ in {'__main__', '__mp_main__'}:
    ui.run(storage_secret='dfkasldkfasldfjsldjkf')