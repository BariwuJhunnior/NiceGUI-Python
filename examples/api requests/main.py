# This example combines NiceGUI for the web interface with httpx for an HTTP request.
# random.choice lets us pick one item from a collection.
import random
import httpx2
from nicegui import ui

# NiceGUI async event handlers are functions that can wait for network work to finish.
# Keeping the HTTP request in an async function prevents the interface from being
# blocked while the request is in progress.
async def show_new_quote():
    # AsyncClient is an httpx client intended for use with async/await.
    # "async with" closes the client automatically when the block is finished.
    async with httpx2.AsyncClient() as client:
        # await pauses this function until the request completes.
        # timeout limits how long the request may wait for a response.
        response = await client.get(url='https://zenquotes.io/api/quotes', timeout=10.0)
        data = response.json()
        # ZenQuotes returns a JSON list of dictionaries. random.choice selects
        # one dictionary, then 'q' and 'a' read that quote's text and author.
        quote_data = random.choice(data)
        quote = quote_data['q']
        author = quote_data['a']
    # Updating the label's text property immediately changes the text shown by NiceGUI.
    label.text = f'"{quote} - {author}"'

# "with" creates a card and makes the indented controls children of that card.
# The CSS classes control layout and appearance using NiceGUI/Tailwind-style utilities.
with ui.card().classes('max-w-md mx-auto mt-20 p-12 gap-12 rounded-2xl shadow-lg border border-gray-100 items-center'):
    # ui.label creates text on the page. We store the element as "label" so its
    # text can be changed later by show_new_quote.
    label = ui.label('Click on "Next Quote" to get a quote') \
        .classes('text-gray-700 italic text-lg text-center font-serif')

    # on_click expects a function to call when the button is pressed.
    # NiceGUI passes no arguments here, so show_new_quote is an appropriate callback.
    ui.button('Next Quote', on_click=show_new_quote) \
        .classes('bg-gray-700 hover:bg-gray-900 text-sm px-4 py-2 rounded-xl shadow-md transition duration-200')

# Start the NiceGUI server and serve the controls defined above.
ui.run()