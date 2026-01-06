from django.shortcuts import render
from django.conf import settings
from openai import OpenAI


def home(request):
    """Simple regulatory text simplifier view."""
    simplified_text = ""
    original_text = ""

    if request.method == "POST":
        original_text = request.POST.get("regulatory_text", "")

        if original_text and settings.OPENAI_API_KEY:
            try:
                client = OpenAI(api_key=settings.OPENAI_API_KEY)

                response = client.chat.completions.create(
                    model="gpt-5-nano",
                    messages=[{
                        "role": "user",
                        "content": f"Simplify this regulatory text into plain English:\n\n{original_text}"
                    }],
                )

                simplified_text = response.choices[0].message.content

            except Exception as e:
                simplified_text = f"Error: {str(e)}"
        elif not settings.OPENAI_API_KEY:
            simplified_text = "Please set your OPENAI_API_KEY in .env file"

    return render(request, 'simplifier/home.html', {
        'original_text': original_text,
        'simplified_text': simplified_text,
    })
