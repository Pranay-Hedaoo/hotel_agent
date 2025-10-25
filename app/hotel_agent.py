import os
from dotenv import load_dotenv
from browser_use import Agent
from browser_use.llm import ChatGoogle  # Gemini through Google provider

def run_hotel_agent(city, checkin, checkout, adults, children, rooms):
    # Load environment variables
    load_dotenv()

    GEMINI_KEY = os.getenv("GEMINI_API_KEY")
    CONTACT_NUMBER = os.getenv("CONTACT_NUMBER", "")
    if not GEMINI_KEY:
        return "❌ GEMINI_API_KEY missing in .env"

    # Define step-by-step automation task
    task = f"""
1. Go to https://www.goibibo.com/hotels/
2. Click 'Login/Signup' and enter contact number {CONTACT_NUMBER} if required
3. In the search box, type city '{city}' and select the first suggestion
4. Click the check-in date input and select date {checkin}
5. Click the check-out date input and select date {checkout}
6. Open the guests/rooms dropdown
7. Set Adults: {adults}, Children: {children}, Rooms: {rooms}
8. Click 'Search' button and wait for results to load
9. Sort the results by 'Price: Low to High'
10. Click on the cheapest hotel to open the booking page
11. STOP before entering payment
    """

    # Initialize Gemini LLM through ChatGoogle
    llm = ChatGoogle(
        model="gemini-1-legacy",  # Ensure this matches your available Gemini model
        api_key=GEMINI_KEY
    )

    # Create browser automation agent
    agent = Agent(task=task, llm=llm, headless=False)  # headless=False to see browser actions
    agent.run_sync()

    return "✅ Hotel agent ran successfully! Check browser for automation."
