from src.states.blogstate import Blog

class BlogNode:

    def __init__(self, llm):
        self.llm = llm

    def title_creation(self, state):
        topic = state["topic"]

        prompt = f"""
Generate an attractive blog title for:
{topic}

Return only title.
"""

        response = self.llm.invoke(prompt)

        return {
            "blog": Blog(
                title=response.content,
                content=""
            )
        }

    def content_generation(self, state):
        topic = state["topic"]

        prompt = f"""
Write a detailed blog on:

{topic}

Use headings and markdown.
"""

        response = self.llm.invoke(prompt)

        blog = state["blog"]
        blog.content = response.content

        return {
            "blog": blog
        }
