from google import genai

client = genai.Client(api_key="AIzaSyDHmqnzID05-B3KBI0EAidpodA-8G5Ae8g")

response = client.models.generate_content(
    model="gemini-3-flash-preview", contents="eaplain the theory of relativity in simple terms"
)
print(response.text)
