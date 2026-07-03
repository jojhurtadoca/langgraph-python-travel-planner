from rest_framework.views import APIView
from rest_framework.response import Response
from graph.builder import get_travel_graph
from dotenv import load_dotenv

load_dotenv()

graph_app = get_travel_graph()

class TravelPlanView(APIView):
    def post(self, request):
        destination = request.data.get("destination", "Paris")
        duration = request.data.get("duration", 3)
        interests = request.data.get("interests", ["sightseeing"])
        
        inputs = {
            "messages": [], # Initial empty chat history
            "destination": destination,
            "duration": duration,
            "interests": interests
        }
        result = graph_app.invoke(inputs)
        return Response({"itinerary": result.get("itinerary", "No itinerary generated.")})
