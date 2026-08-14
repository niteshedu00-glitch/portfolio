"""
Populates the site with Nitesh Verma's real portfolio content.
Run with:

    python manage.py shell < seed_data.py

Re-run any time to reset content back to these values — it clears each
table before re-creating it. Edit this file directly, or just use the
Django admin at /admin/ going forward.
"""
from core.models import Profile, Skill
from projects.models import Project, Technology
from blog.models import Post, Tag
from django.utils.text import slugify

# ---------------------------------------------------------------------------
# Profile
# ---------------------------------------------------------------------------
Profile.objects.all().delete()
profile = Profile.objects.create(
    name="Nitesh Verma",
    tagline="Aspiring AI & Full Stack Technology Professional",
    bio=(
        "I'm a full stack and AI developer with hands-on experience across "
        "web development and application support. I work with React.js, "
        "Node.js, Express.js, and MongoDB day to day, and I'm deeply into "
        "Generative AI — building with Large Language Models, LangChain, "
        "prompt engineering, RAG pipelines, and multi-agent AI systems.\n\n"
        "Currently a Programmer at Tata Consultancy Services, where I "
        "resolve application issues, support end users, and help keep "
        "production systems stable. Before that I worked on geospatial "
        "visualization tooling and built responsive web apps at Webify "
        "Solution. I care about writing clean, scalable code and shipping "
        "software that's genuinely useful."
    ),
    email="nitesh.edu00@gmail.com",
    location="Noida, New Delhi",
    github_url="https://github.com/Niteshverma001",
)
# Attach the uploaded resume file (already copied into media/resume/)
profile.resume.name = "resume/Nitesh_Verma_Resume.pdf"
profile.save()

# ---------------------------------------------------------------------------
# Skills
# ---------------------------------------------------------------------------
Skill.objects.all().delete()
skills_data = [
    ("Python", "language"),
    ("JavaScript", "language"),
    ("SQL", "language"),
    ("Java", "language"),
    ("React.js", "framework"),
    ("Node.js", "framework"),
    ("Express.js", "framework"),
    ("LangChain", "framework"),
    ("FastAPI", "framework"),
    ("Tailwind CSS", "framework"),
    ("MongoDB", "tool"),
    ("MySQL", "tool"),
    ("FAISS", "tool"),
    ("AWS", "tool"),
    ("Git/GitHub", "tool"),
    ("LLMs", "other"),
    ("Prompt Engineering", "other"),
    ("RAG", "other"),
    ("AI Agents", "other"),
]
for i, (name, cat) in enumerate(skills_data):
    Skill.objects.create(name=name, category=cat, order=i, proficiency=85)

# ---------------------------------------------------------------------------
# Projects
# ---------------------------------------------------------------------------
Project.objects.all().delete()


def make_project(title, summary, description, tech_names, featured, order):
    p = Project.objects.create(
        title=title,
        slug=slugify(title),
        summary=summary,
        description=description,
        is_featured=featured,
        order=order,
    )
    techs = [Technology.objects.get_or_create(name=t)[0] for t in tech_names]
    p.technologies.set(techs)
    return p


make_project(
    "Synapse – Multi-Agent AI Research System",
    "A multi-agent AI system that turns a single topic into a full research report.",
    (
        "Synapse automates the process of producing a comprehensive research "
        "report from a single topic, using a four-agent workflow: a Search "
        "Agent, a Reader Agent, a Writer Chain, and a Critic Chain, each "
        "handling information retrieval, content analysis, report "
        "generation, and quality review.\n\n"
        "It integrates the Tavily Search API and web scraping to pull "
        "reliable, up-to-date information from multiple sources, then runs "
        "it through an LLM-powered generation pipeline to produce "
        "structured, well-formatted reports. An automated review mechanism "
        "checks factual accuracy and clarity before the final report ships."
    ),
    ["Python", "LangChain", "Tavily API", "BeautifulSoup", "OpenAI", "Gemini", "Groq"],
    featured=True,
    order=1,
)

make_project(
    "AI Chatbot",
    "A context-aware AI chatbot with a real-time Streamlit interface.",
    (
        "An AI-powered chatbot built with FastAPI and Streamlit that "
        "delivers intelligent, context-aware responses through a clean, "
        "real-time conversational interface.\n\n"
        "The backend exposes RESTful APIs and integrates the Mistral AI "
        "API for natural, human-like responses. LangChain handles prompt "
        "engineering and conversation management, while Pydantic models "
        "keep outputs structured across a scalable, multi-turn backend."
    ),
    ["Python", "FastAPI", "Streamlit", "LangChain", "Mistral AI", "Pydantic"],
    featured=True,
    order=2,
)

make_project(
    "AI Information Extractor",
    "Turns unstructured text into validated, structured JSON using an LLM.",
    (
        "An information extraction tool that converts free-text input into "
        "structured JSON using an LLM, with an interactive Streamlit UI for "
        "instant results.\n\n"
        "LangChain prompt templates and Pydantic models extract and "
        "validate specific fields (title, release year, genre, cast, "
        "director, summary), and the Mistral AI API produces accurate, "
        "machine-readable output with minimal post-processing — making the "
        "content ready for downstream integrations."
    ),
    ["Python", "LangChain", "Mistral AI", "Pydantic", "Streamlit"],
    featured=True,
    order=3,
)

make_project(
    "Booking App",
    "An Airbnb-inspired booking platform built on the MERN stack.",
    (
        "A full-stack booking web app inspired by Airbnb, with user "
        "authentication, property listings, and booking management.\n\n"
        "Built with a focus on backend efficiency and modular code "
        "organization, structured for future scalability as new features "
        "get added."
    ),
    ["MongoDB", "Express.js", "React.js", "Node.js"],
    featured=False,
    order=4,
)

# ---------------------------------------------------------------------------
# Blog (optional starter post — edit or delete anytime from /admin/)
# ---------------------------------------------------------------------------
Tag.objects.all().delete()
ai_tag = Tag.objects.create(name="AI", slug="ai")
langchain_tag = Tag.objects.create(name="LangChain", slug="langchain")

Post.objects.all().delete()
post = Post.objects.create(
    title="Building Synapse: A Multi-Agent Research System",
    slug=slugify("Building Synapse: A Multi-Agent Research System"),
    excerpt="Notes on designing a four-agent LLM pipeline that goes from topic to finished report.",
    content=(
        "One of the more interesting problems I've worked on is getting "
        "multiple LLM agents to collaborate on a single task instead of "
        "just chaining prompts together.\n\n"
        "Synapse splits research into four roles: a Search Agent that "
        "gathers sources, a Reader Agent that analyzes them, a Writer "
        "Chain that drafts the report, and a Critic Chain that reviews it "
        "for accuracy and clarity before anything ships. Splitting the "
        "work this way made the output noticeably more reliable than a "
        "single end-to-end prompt.\n\n"
        "I'll be writing more about the agent design and prompt structure "
        "in future posts."
    ),
    status="published",
)
post.tags.set([ai_tag, langchain_tag])

print("Seed data created for Nitesh Verma.")
