from openai import OpenAI

client = OpenAI(api_key="OPENAI_API_KEY")

def generate_summary(resume_text):

    prompt = f"""
    Extract the following from this resume:

    Name
    Skills
    Experience Summary

    Resume:
    {resume_text}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content