# DevOps Deployment Guide: Streamlit Community Cloud

Congratulations on reaching the deployment phase! Getting your application running on the cloud so anyone in the world can access it via a URL is a massive milestone for an internship project.

This guide will walk you through deploying your "AI-Powered Intelligent Chatbot" to **Streamlit Community Cloud** (which is completely free and optimized for Streamlit apps).

---

## 1. Project Verification & Preparation

Before we upload anything to the internet, we must ensure our local project is production-ready. 

**✅ What we have already optimized for you:**
1. **Startup Validation:** Your `app.py` actively checks if `.pkl` models or API keys are missing and displays a user-friendly UI warning instead of crashing.
2. **Optimized Startup Time:** We used the `@st.cache_resource` decorator on `load_components()` in `app.py`. This ensures the heavy ML models (`intent_model.pkl`) and SQLite database connections are loaded exactly **once** when the server starts, rather than every time a user types a message.
3. **Production `requirements.txt`:** All dependencies (`streamlit`, `scikit-learn`, `google-generativeai`, `pandas`, etc.) are explicitly versioned.

### Final Local Checklist
- [ ] Your `models/intent_model.pkl` and `models/vectorizer.pkl` exist (meaning you successfully ran `train_model.py`).
- [ ] You have created a GitHub account.
- [ ] You have installed Git on your computer.

---

## 2. Pushing Code to GitHub

Streamlit Community Cloud pulls your code directly from a public or private GitHub repository.

1. Open your terminal in your project folder (`Chatbot_Using_AI`).
2. Run the following commands to initialize Git and commit your code:
   ```bash
   git init
   git add .
   git commit -m "Initial commit for production deployment"
   ```
   *(Note: Ensure your `.gitignore` file contains `.env`, `__pycache__/`, `logs/`, and `*.db`. **Never** commit your `.env` file to GitHub!)*
3. Create a new repository on [GitHub](https://github.com/) (e.g., named `internship-ai-chatbot`).
4. Follow the instructions on GitHub to push your local code to the repository:
   ```bash
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/internship-ai-chatbot.git
   git push -u origin main
   ```

---

## 3. Deploying to Streamlit Community Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io/) and log in with your GitHub account.
2. Click the **"New app"** button.
3. Select **"Use existing repo"**.
4. Fill in the deployment form:
   - **Repository:** Select your `internship-ai-chatbot` repository.
   - **Branch:** `main`
   - **Main file path:** `app.py`
5. **DO NOT CLICK DEPLOY YET!** You must configure your environment variables first.

---

## 4. Best Practices for Environment Variables (Secrets)

Because you did not upload your `.env` file to GitHub (which is the correct, secure practice), the cloud server currently has no idea what your `GEMINI_API_KEY` is. If you deploy now, our error-handling logic will trigger, and the bot will say the key is missing.

To securely inject your API key in Streamlit Cloud:
1. In the Streamlit deployment screen, before clicking "Deploy", click on **"Advanced settings..."**
2. You will see a text box labeled **"Secrets"**.
3. Paste your Gemini API key in TOML format (which works just like your `.env` file):
   ```toml
   GEMINI_API_KEY="AIzaSyYourActualAPIKeyGoesHere123"
   ```
   *(Streamlit automatically parses these secrets into standard OS environment variables, meaning our `os.getenv("GEMINI_API_KEY")` code will work perfectly without any modifications!)*
4. Click **Save**, then click **Deploy!**

---

## 5. Common Deployment Issues & Solutions

Even with careful preparation, cloud deployments can be tricky. Here is how to troubleshoot:

### Error: "ModuleNotFoundError: No module named 'sklearn'"
**Cause:** Streamlit Cloud doesn't know what libraries to install.
**Solution:** Ensure your `requirements.txt` is spelled correctly, is located in the root directory, and contains `scikit-learn==1.4.1.post1`.

### Issue: The Chat History Disappears After a Few Hours
**Cause:** Streamlit Community Cloud puts apps to "sleep" after periods of inactivity, and the virtual container is destroyed. Because we are using a local `sqlite3` database file (`chat_history.db`), the database gets wiped every time the app goes to sleep.
**Solution:** For a free internship project, this is completely acceptable. However, in an enterprise environment, you would solve this by migrating from SQLite to a managed cloud database (like PostgreSQL on Supabase or AWS RDS).

### Issue: "System Warning: Local ML models missing"
**Cause:** You forgot to push the `models/` folder to GitHub, or it was included in your `.gitignore`.
**Solution:** Ensure `models/intent_model.pkl` and `models/vectorizer.pkl` are committed to your GitHub repository so the cloud server can load them.
