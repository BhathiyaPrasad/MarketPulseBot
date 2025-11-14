# How to Get API Keys for Economic News Chatbot

This guide will walk you through obtaining the API keys needed for the chatbot.

## Required API Keys

### 1. Tavily API Key (Required for Real-Time News)
**Purpose:** Searches Google for the latest economic news articles in real-time  
**Cost:** Free tier available (1,000 searches/month)  
**Fallback:** If not provided, the chatbot uses sample articles

#### Steps to Get Tavily API Key:

1. **Visit Tavily Website**
   - Go to: https://www.tavily.com/
   - Click "Get Started" or "Sign Up"

2. **Create an Account**
   - Sign up with your email or use Google/GitHub account
   - Verify your email address

3. **Get Your API Key**
   - After logging in, go to your dashboard: https://app.tavily.com/
   - Navigate to "API Keys" section
   - Your API key will be displayed (looks like: `tvly-xxxxxxxxxxxxxxxxxxxx`)
   - Copy this key

4. **Set the Key**
   - See "How to Set API Keys" section below

**Why Tavily?** Tavily is optimized for AI applications and searches Google to find the most relevant, up-to-date economic news. It's designed specifically for feeding information to AI models like OpenAI.

---

### 2. OpenAI API Key (Required for Intelligent Responses)
**Purpose:** Processes and synthesizes economic news into intelligent, conversational answers  
**Cost:** Pay-as-you-go (very affordable for personal use, ~$0.0015 per 1K tokens)  
**Fallback:** If not provided, uses simple bullet-point format (not recommended)

#### Steps to Get OpenAI API Key:

1. **Visit OpenAI Platform**
   - Go to: https://platform.openai.com/
   - Click "Sign Up" or "Log In"

2. **Create an Account**
   - Sign up with email or use Google/Microsoft account
   - Verify your email and phone number

3. **Add Payment Method** (Required for API access)
   - Go to: https://platform.openai.com/account/billing
   - Add a payment method (credit card)
   - Note: You get $5 free credit to start

4. **Create API Key**
   - Go to: https://platform.openai.com/api-keys
   - Click "Create new secret key"
   - Give it a name (e.g., "Economic Chatbot")
   - Copy the key immediately (starts with `sk-`)
   - ⚠️ **Important:** You won't be able to see it again, so save it!

5. **Set the Key**
   - See "How to Set API Keys" section below

---

## How to Set API Keys

You have three options to set your API keys:

### Option 1: Create a `.env` File (Easiest - Recommended)

1. **Create a file named `.env`** in the root directory of your project (same folder as `api_server.py`)

2. **Add your keys to the file:**
   ```
   NEWSAPI_KEY=your_newsapi_key_here
   OPENAI_API_KEY=sk-your_openai_key_here
   ```

3. **Save the file** - The API server will automatically load it when you start it

**Example `.env` file:**
```
TAVILY_API_KEY=tvly-xxxxxxxxxxxxxxxxxxxx
OPENAI_API_KEY=sk-proj-abc123def456ghi789jkl012mno345pqr678stu901vwx234yz
```

---

### Option 2: Set Environment Variables (Windows PowerShell)

Open PowerShell and run:

```powershell
$env:TAVILY_API_KEY="tvly-your_tavily_key_here"
$env:OPENAI_API_KEY="sk-your_openai_key_here"
```

**Note:** These only last for the current PowerShell session. Close the terminal and you'll need to set them again.

---

### Option 3: Set Environment Variables (Windows Command Prompt)

Open CMD and run:

```cmd
set TAVILY_API_KEY=tvly-your_tavily_key_here
set OPENAI_API_KEY=sk-your_openai_key_here
```

**Note:** These only last for the current CMD session.

---

### Option 4: Set Environment Variables Permanently (Windows)

1. **Open System Properties:**
   - Press `Win + X` and select "System"
   - Click "Advanced system settings"
   - Click "Environment Variables"

2. **Add New Variables:**
   - Under "User variables", click "New"
   - Variable name: `TAVILY_API_KEY`
   - Variable value: `tvly-your_key_here`
   - Click "OK"
   - Repeat for `OPENAI_API_KEY`

3. **Restart your terminal/IDE** for changes to take effect

---

## Verify Your Keys Are Working

### Test Tavily Key:

1. Start your API server:
   ```bash
   python api_server.py
   ```

2. Check the console output - if it successfully loads articles from Google search, your Tavily key is working

### Test OpenAI Key:

1. Make sure your `.env` file has the `OPENAI_API_KEY` set
2. Start the API server
3. Ask a question through the frontend
4. If you get a conversational, well-formatted answer (not just bullet points), OpenAI is working

---

## Troubleshooting

### "No articles available" Error
- **Problem:** Tavily key might be invalid or expired
- **Solution:** 
  - Check your key at https://app.tavily.com/
  - Make sure you haven't exceeded the free tier limit (1,000 searches/month)
  - Verify the key is set correctly in your `.env` file
  - Ensure the key starts with `tvly-`

### OpenAI Not Working
- **Problem:** API key not found or invalid
- **Solution:**
  - Verify the key starts with `sk-`
  - Check your OpenAI account has credits: https://platform.openai.com/account/billing
  - Make sure the key is set in your `.env` file
  - Restart the API server after adding the key

### Keys Not Loading from `.env` File
- **Problem:** File location or format issue
- **Solution:**
  - Make sure `.env` is in the root directory (same folder as `api_server.py`)
  - No spaces around the `=` sign: `KEY=value` not `KEY = value`
  - No quotes needed: `KEY=value` not `KEY="value"`
  - Restart the API server after adding keys

---

## Security Notes

⚠️ **Important Security Tips:**

1. **Never commit `.env` files to Git** - They're already in `.gitignore`
2. **Don't share your API keys** publicly
3. **Rotate keys** if you suspect they've been compromised
4. **Use different keys** for development and production
5. **Monitor usage** regularly to avoid unexpected charges

---

## Free Tier Limits

### Tavily Free Tier:
- 1,000 searches per month
- Advanced search depth
- Perfect for development and personal use
- Upgrade available for higher limits

### OpenAI:
- Pay-as-you-go pricing
- GPT-3.5-turbo: ~$0.0015 per 1K tokens (very cheap)
- $5 free credit when you sign up
- Monitor usage at: https://platform.openai.com/usage

---

## Need Help?

- **Tavily Documentation:** https://docs.tavily.com/
- **Tavily Support:** https://help.tavily.com/
- **OpenAI Support:** https://help.openai.com/
- **Project Issues:** Check the README.md file

## How It Works Together

1. **Tavily** searches Google for the latest economic news based on your query
2. **TF-IDF Retrieval** finds the most relevant articles from the search results
3. **OpenAI GPT-3.5** processes the articles and synthesizes them into intelligent, conversational answers
4. The chatbot returns a well-formatted response with source links

This combination gives you real-time, accurate, and intelligent economic news analysis!

