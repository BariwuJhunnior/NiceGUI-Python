# This example uses NiceGUI for the interface and httpx2 for asynchronous API requests.
# The CocktailDB endpoint is queried whenever the search input changes.
import asyncio
import httpx2
from nicegui import events, ui

# A shared AsyncClient lets requests reuse an HTTP connection.
api = httpx2.AsyncClient()
# Keep track of the active search request so a newer search can cancel the older one.
# The colon creates a type annotation; = None initializes the variable to no active task.
running_query: asyncio.Task | None = None

async def search(e: events.ValueChangeEventArguments) -> None:
    """Search for cocktails as you type."""
    # Search must update the module-level running_query variable.
    global running_query # pylint: disable=global-statement # noqa: PLW0603
    # If the user types again before the previous request finishes, cancel that request.
    if running_query:
        running_query.cancel()
    # Move the search field toward the top once searching begins.
    search_field.classes('mt-2', remove='mt-24')
    # Removing old cards prevents results from unrelated searches from remaining visible.
    results.clear()

    # Wrap the HTTP coroutine in a task so it can be cancelled later.
    # e.value is the current text entered in the search field.
    request_task = asyncio.create_task(api.get(f'https://www.thecocktaildb.com/api/json/v1/1/search.php?s={e.value}'))
    running_query = request_task
    try:
        response = await request_task
    except asyncio.CancelledError:
        # A newer search cancels this request's task. This can make await raise
        # CancelledError, so stop processing this older search instead of displaying stale results.
        return
    # An empty response has no usable JSON to display.
    if response.text == '':
        if running_query is request_task:
            running_query = None
        return
    # Entering the results context makes newly created elements children of results.
    with results:
        # CocktailDB uses drinks: null when no cocktails match; [] makes both cases
        # behave like an empty collection.
        for drink in response.json()['drinks'] or []:
            # The context manager places the label inside the image container.
            with ui.image(drink['strDrinkThumb']).classes('w-64'):
                ui.label(drink['strDrink']).classes('absolute-bottom text-subtitle2 text-center')
    # Clear only this search's task so an older callback cannot erase a newer active task.
    if running_query is request_task:
        running_query = None

# Create an initially focused search field. Its top margin creates room before it moves upward.
search_field = ui.input(on_change=search) \
    .props('autofocus outlined rounded item-aligned input-class="ml-3"') \
    .classes('w-95 self-center mt-24 transition-all')
# results is a row containing the drink cards created by search.
results = ui.row()


# Start the NiceGUI server and serve the elements defined above.
ui.run()