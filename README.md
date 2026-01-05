<p align="center">
  <img src="web-security-academy-logo.svg" alt="PortSwigger Web Security Academy Logo"/>
</p>

# PortSwigger Labs: My Learning Journey
This repository serves as my personal progress log for the PortSwigger Web Security Academy, documenting my path through web security learning. Rather than listing every step for every lab, I focus on specific technical insights, the tools I used, and the scripts I developed.

## 💉 SQL Injection (SQLi)

### Overview
I began with the SQLi path, initially solving labs directly in the browser. As the challenges increased in complexity, I started to use more professional tools (the ones that was suggested). Due to the limitations of **Burp Suite Community Edition**, I developed Python scripts to help assist with labs requiring brute-force attacks. Over time, I improved theses scripts by refactoring the code for better readability and switching the **linear search** to **binary search** to speed up the proccess.

Unfortunately, I coudn't finish the last two labs because the required tool (**Burp Collaborator**) is only available in the paid version. While I found **Interactsh** as a potential alternative, the labs are designed around Burp's tool, so I may revisit them later. Overall, this experience highlighted why injection remains one of the most critical web vulnerabilities, as reflected in its high ranking on the **[OWASP Top 10 2025](https://owasp.org/Top10/2025/)**.

### Used tools
- **Burp Suite**
  - **Hackvertor:** a Burp extension that helps with encode and decode
  - **Repeater and Intruder:** Native tools for request manipulation and automated testing
- **Python:** To automate tasks and attacks.
- **Binary Search:** To optimize data retrieval.

### Key Learning Outcomes
- Mastering the fundamentals of Burp Suite to intercept and modify HTTP requests.
- Identifying and exploiting various SQLi vulnerabilities.
- Developing Python scripts to automate brute-force and time-based SQLi attacks.
- Understanding syntax differences between various database types and their respective SQL commands.

