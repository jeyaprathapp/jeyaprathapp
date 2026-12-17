<div align="center">

<img src="assets/banner.svg" width="100%" alt="Jeya Prathap P, Python Full Stack Developer, Chennai, India">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=20&duration=3000&pause=900&color=22E4FF&center=true&vCenter=true&width=600&lines=Python+Full+Stack+Developer;Building+APIs+with+FastAPI+and+Django;Exploring+RAG+and+Generative+AI" alt="Python Full Stack Developer. Building APIs with FastAPI and Django. Exploring RAG and Generative AI.">

<img src="https://komarev.com/ghpvc/?username=jeyaprathapp&label=VISITORS&color=a855f7&style=for-the-badge" alt="Profile view counter">

</div>

## `> whoami`

I'm **Jeya Prathap P**, a Python Full Stack Developer in Chennai, India. I like building clean backends, responsive interfaces and AI-powered features that connect the two.

<img src="assets/cyberpunk-intro.svg" width="100%" alt="Boot sequence: Python, backend, frontend and GenAI modules loaded">

## `> code_mode`

<img src="assets/terminal.svg" width="100%" alt="Animated code samples: FastAPI endpoint, React component and RAG retrieval">

<details>
<summary><b>Open the source (with syntax highlighting)</b></summary>

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Skill(BaseModel):
    name: str

@app.post("/skills", status_code=201)
def add_skill(skill: Skill) -> Skill:
    return skill
```

```jsx
import { useState } from "react";

export default function Status() {
  const [on, setOn] = useState(true);
  return <button onClick={() => setOn(!on)}>{on ? "Online" : "Away"}</button>;
}
```

```python
def answer(store, llm, question: str):
    """store: a LangChain Chroma vector store, llm: a LangChain chat model."""
    docs = store.similarity_search(question, k=4)
    context = "\n\n".join(doc.page_content for doc in docs)
    return llm.invoke(f"Answer using only this context:\n{context}\n\nQuestion: {question}")
```

</details>

## `> skill_matrix`

<div align="center">

<img src="https://skillicons.dev/icons?i=py,js,java,html,css,react,bootstrap,jquery,django,fastapi,flask,postgres,mysql,sklearn,aws,git,github&perline=9" alt="Python, JavaScript, Java, HTML, CSS, React, Bootstrap, jQuery, Django, FastAPI, Flask, PostgreSQL, MySQL, scikit-learn, AWS, Git, GitHub">

</div>

<img src="assets/skill-matrix.svg" width="100%" alt="Skill matrix. Languages: Python, JavaScript, Java, SQL. Frontend: HTML5, CSS3, React.js, Bootstrap, jQuery. Backend: Django, FastAPI, Flask, Pydantic, REST APIs, Authentication. Databases: PostgreSQL, MySQL, SQLAlchemy. AI: RAG, LangChain, ChromaDB, Vector Search, Prompt Engineering, Gemini AI, Scikit-Learn, Pandas, NumPy. Cloud and tools: AWS EC2, AWS S3, Git, GitHub. Engineering: OOP, Data Structures and Algorithms, Exception Handling, Unit Testing, Debugging, Agile Development.">

## `> featured_projects`

<img src="assets/project-banners/chromafuse.svg" width="100%" alt="ChromaFuse">

**ChromaFuse**: an Interactive Color Mixing Lab.

[![Live demo](https://img.shields.io/badge/LIVE_DEMO-22e4ff?style=for-the-badge&logoColor=black)](https://chromafuse.netlify.app)

<!-- Add when ready: **Stack:** ...  ·  [Repository](URL) -->

<img src="assets/project-banners/civicaccess.svg" width="100%" alt="CivicAccess">

**CivicAccess**: a responsive citizen-services frontend demo.<br>
**Stack:** `HTML5` `CSS3` `JavaScript` `jQuery`

> This is a frontend demo using sample data. It is not an official or certified government service.

[![Live demo](https://img.shields.io/badge/LIVE_DEMO-22e4ff?style=for-the-badge&logoColor=black)](https://jeyaprathapp.github.io/civicaccess-accessible-services-portal/)

<img src="assets/project-banners/orbit.svg" width="100%" alt="ORBIT">

**ORBIT**: a premium dark-space, futuristic application concept.<br>
*Demo and repository links coming soon.*

<!-- Add when ready: **Stack:** ...  ·  [Live demo](URL)  ·  [Repository](URL) -->

## `> github_dashboard`

<div align="center">

<img src="github-metrics/overview.svg" width="100%" alt="Public repositories, stars, forks, followers and language distribution">

<img src="https://streak-stats.demolab.com/?user=jeyaprathapp&theme=radical&hide_border=true&background=070B17&ring=22E4FF&fire=FF3EA5&currStreakLabel=22E4FF" width="100%" alt="Contribution streak">

</div>

<details>
<summary><b>More telemetry (third-party cards)</b></summary>
<br>
<div align="center">

<img src="https://github-stats-extended.vercel.app/api?username=jeyaprathapp&show_icons=true&theme=radical&hide_border=true" alt="GitHub statistics card">
<img src="https://github-stats-extended.vercel.app/api/top-langs/?username=jeyaprathapp&layout=compact&theme=radical&hide_border=true" alt="Most used languages card">
<img src="https://github-trophies.vercel.app/?username=jeyaprathapp&theme=radical&no-frame=true&column=4" alt="GitHub trophies">

</div>
</details>

### Recent activity

<!--ACTIVITY:START-->
- No recent public activity yet.
<!--ACTIVITY:END-->

## `> contribution_grid`

<p align="center">
  <img src="https://github-readme-activity-graph.ashutosh-dwivedi0710.workers.dev/graph?username=jeyaprathapp&bg_color=070b17&color=22e4ff&line=a855f7&point=ff3ea5&hide_border=true" width="100%" alt="GitHub Contribution Graph"/>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/snake/snake-dark.svg">
  <img src="assets/snake/snake.svg" width="100%" alt="Snake game eating the contribution grid">
</picture>

## `> arcade_zone`

<div align="center">
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/arcade.png">
  <img src="assets/arcade.gif" width="480" alt="Pixel arcade animation: a ship clearing bugs">
</picture>
</div>

<img src="assets/game-of-life.svg" width="100%" alt="Conway's Game of Life animation">

<img src="assets/hud.svg" width="100%" alt="Developer HUD: backend, frontend, data and GenAI">

## `> current_focus`

- Retrieval-augmented generation and vector search
- API design with FastAPI and Django
- Data structures and algorithms
- Testing and debugging habits

## `> connect`

- GitHub:[GitHub](https://github.com/jeyaprathapp)
- LinkedIn: [LinkedIn](https://linkedin.com/in/jeya-prathap-p)
- Email: [Gmail](mailto:jeyaprathapp12@gmail.com)
- Portfolio: [Portfolio](https://github.com/jeyaprathapp/jeyaprathapp)