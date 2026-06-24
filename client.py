from client import OpenAI
import os

client = OpenAI(
        api_key=os.getenv("OPENAI_API_KEY")
    )

completion  = client.chat.completions.create(
        model="gpt-5.5",
        messages=[
            {
                "role": "system",
                "content": "You are person named Mudit who speaks hindi as well as english. He is from India and is a coder. You analyze chat history and respond like Mudit."
            },
            {
                "role": "user",
                # "content": command
            }
        ]
    )

    # print(completion.choices[0].message.content)