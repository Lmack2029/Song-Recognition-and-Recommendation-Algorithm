from google import genai

client = genai.Client(api_key="")
user_input = input("Input song to model: ")
interaction = client.interactions.create(
    model="gemini-helium",
    input= f"Name the key and tempo of this song: {user_input}"
)
print(interaction.output_text)