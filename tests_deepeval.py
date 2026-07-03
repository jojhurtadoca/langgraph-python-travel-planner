import os
from deepeval import assert_test
from deepeval.test_case import LLMTestCase
from deepeval.metrics import AnswerRelevancyMetric, FaithfulnessMetric, HallucinationMetric

def test_travel_itinerary_quality():
    test_case = LLMTestCase(
        input="Plan a 3-day trip to Tokyo visiting technical landmarks.",
        actual_output="Day 1: Akihabara Electric Town. Day 2: Miraikan Museum. Day 3: TeamLab Borderless.",
        retrieval_context=["Tokyo's top tech spots include Akihabara and science museums like Miraikan."]
    )
    
    # Relevancy: Does it plan a trip to Tokyo as requested?
    relevancy = AnswerRelevancyMetric(threshold=0.7)
    # Faithfulness: Is it based on the tech spot context?
    faithfulness = FaithfulnessMetric(threshold=0.7)
    # Hallucination: Ensure it doesn't invent landmarks not in reality
    hallucination = HallucinationMetric(threshold=0.7)
    
    assert_test(test_case, [relevancy, faithfulness, hallucination])

def test_mcp_weather_integration():
    test_case = LLMTestCase(
        input="What's the weather like for my trip to Madrid?",
        actual_output="According to the TravelTools MCP, it is sunny and 25°C in Madrid.",
        retrieval_context=["MCP tool 'get_weather' returned 'sunny, 25°C' for Madrid."]
    )
    metric = AnswerRelevancyMetric(threshold=0.8)
    assert_test(test_case, [metric])
