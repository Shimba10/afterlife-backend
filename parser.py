from openai import OpenAI
import base64, json

client = OpenAI(api_key="YOUR_OPENAI_KEY")

def parse_death_certificate(file_path: str):
    with open(file_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()

    prompt = """
    Extract details from this death certificate.

    Return ONLY JSON:
    {
      "full_name":"",
      "date_of_birth":"",
      "date_of_death":"",
      "certificate_number":"",
      "address":"",
      "city":"",
      "state":"",
      "country":""
    }
    """

    res = client.chat.completions.create(
        model="gpt-4o",
        messages=[{
            "role":"user",
            "content":[
                {"type":"text","text":prompt},
                {"type":"image_url","image_url":{"url":f"data:image/png;base64,{b64}"}}
            ]
        }],
        temperature=0
    )

    txt = res.choices[0].message.content

    try:
        return json.loads(txt)
    except:
        return {"error":"parse_failed","raw":txt}
