<p align="center">
  <img src="web-security-academy-logo.svg" alt="PortSwigger Web Security Academy Logo"/>
</p>

# <p align="center">PortSwigger Labs: My Learning Journey</p>
This repository serves as my personal progress log for the PortSwigger Web Security Academy, documenting my path through web security learning. Rather than listing every step for every lab, I focus on specific technical insights, the tools I used, and the scripts I developed. [Click here to see all the Learning Paths available](https://portswigger.net/web-security/learning-paths).

## 📑 Table of Contents
1. [💉 SQL Injection (SQLi)](#-sql-injection-sqli)
1. [🌐 Server-side Vulnerabilities](#-server-side-vulnerabilities)

<details>
<summary><b>Remaining Learning Paths (Click to expand)</b></summary>

3. Path traversal
2. Authentication vulnerabilities
3. File upload vulnerabilities
4. Server-side request forgery (SSRF) attacks
5. Cross-site request forgery (CSRF)
6. Race conditions
7. NoSQL injection
1. Cross-origin resource sharing (CORS)
2. GraphQL API vulnerabilities
3. Clickjacking (UI redressing)
4. Prototype pollution
5. WebSockets vulnerabilities
6. Web cache deception
7. API testing
8. Web LLM attacks

</details>

---
## 💉 SQL Injection (SQLi)

#### 🎯 Overview
I began with the SQLi path, initially solving labs directly in the browser. As the challenges increased in complexity, I started to use more professional tools (the ones that were suggested). Due to the limitations of **Burp Suite Community Edition**, I developed [Python scripts](./SQL%20Injection%20-%20scripts/) to help assist with labs requiring brute-force attacks. Over time, I improved these scripts by refactoring the code for better readability and switching the **linear search** to **binary search** to speed up the process.

Unfortunately, I couldn't finish the last two labs because the required tool (**Burp Collaborator**) is only available in the paid version. While I found **Interactsh** as a potential alternative, the labs are designed around Burp's tool, so I may revisit them later. Overall, this experience highlighted why injection remains one of the most critical web vulnerabilities, as reflected in its high ranking on the **[OWASP Top 10 2025](https://owasp.org/Top10/2025/)**.

#### 🛠️ New tools
- **Burp Suite**
  - **Hackvertor:** A Burp extension that helps with encode and decode.
  - **Repeater and Intruder:** Native tools for request manipulation and automated testing.
- **Python:** To automate tasks and attacks.
- **Binary Search (Algorithm):** To optimize data retrieval.

#### 🧠 Key Learning Outcomes
- **Port Swigger most basic tool:** Mastering the fundamentals of Burp Suite to intercept and modify HTTP requests.
- **Dangers of SQLi:** Identifying and exploiting various SQLi vulnerabilities.
- **Automation:** Developing Python scripts to automate brute-force and time-based SQLi attacks.
- **Database technologies:** Understanding syntax differences between various database types (MySQL, PostgreSQL, Oracle) and their respective SQL commands.

---
## 🌐 Server-side vulnerabilities

#### 🎯 Overview
This path served as an introductory dive into the core principles of server-side security. While the content moved quickly, it encouraged me to explore fundamental technologies like **PHP server integration**, **MIME type handling**, and **OS-level command execution**.

Beyond the theory, I tried once more to focus on automation. Writing [custom scripts](./Server-side%20Vulnerabilities/) to solve labs has provided a deeper sense of accomplishment and reinforced how these vulnerabilities are exploited in real-world scenarios.

#### 🛠️ New tools
- **Gemini AI:** Utilized as a research partner to clarify complex security concepts, verify documentation sources and help me with English grammar.

#### 🧠 Key Learning Outcomes
- **Expanded Attack Surface:** Gained a broader perspective on the diverse entry points and methods used to compromise web servers.
- **System Internals:** Developed a better understanding of how web servers work behind the scenes and some of the more explotable vulnerabilities they may face.