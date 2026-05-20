import os
import json
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_team_email(
    template: str,
    team_data: list[dict],
    quote: str,
    book_title: str,
    book_page: str,
) -> dict:
    prompt = f"""
You are an expert professional email writing assistant.

Your task is to write ONE collective email addressed to the whole team.

You must use:
1. The email template
2. The team information from the CSV/Google Sheet
3. The quote and its references

Important rules:
- Generate only ONE email, following exactly the template.
- Each time a person is called by his role, use his first name instead.
- If two persons have the same first name, add their initial's last name to make the difference. For example, if Paul Tom and Paul Bam
are in the team, name them by Paul T. and Paul B.
- If one person has more than one role, write only once his name at the beginning of the email. For example, if Eric Human has the roles
of ouverture_session and organisateur_meetup, greet him once by writing cher Eric only one time.
- If the template is written in French, take account of the gender of each person to adapt the sentence accordingly. For example, if
Adele is of a female gender, write "chère Adele" instead of "cher Adele", and "tu es invitée" instead of "tu es invité".
- If Adele is of female gender,you should write "en tant qu'animatrice principale, pour toi Adele" instead of "en tant qu'animateur
principal, pour toi Adele", or "en tant qu'animatrice adjointe, pour toi Adele" instead of
"en tant qu'animateur adjoint, pour toi Adele".
- At the beginning of the email, do not repeat a person's name even if he has more than one role.
- Respect the structure, tone, and intention of the template.
- Include in the resulting email, the photo that is in the template.
- The resulting email should be exactly like the template.
- Please, italicize the book title.
- Address the recipients collectively, for example: "Dear team," or another appropriate greeting based on the template.
- Use the team information to understand who the email is addressed to.
- Do not over-personalize for each person.
- Include the quote naturally.
- Mention the reference: book title and page.
- Do not invent facts.
- Keep the email professional, warm, and clear exactly like the template suggests.
- Return a JSON object with exactly three fields:
  - subject
  - body
  - recipients_summary

Team information:
{team_data}

Template:
{template}

Quote:
"{quote}"

Book title:
{book_title}

Book page:
{book_page}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": "You write clear and collective emails for teams based on the template.",
            },
            {"role": "user", "content": prompt},
        ],
        temperature=0.4,
        response_format={"type": "json_object"},
    )

    return json.loads(response.choices[0].message.content)