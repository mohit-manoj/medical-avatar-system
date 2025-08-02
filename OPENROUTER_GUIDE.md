# 🔑 OpenRouter API Integration Guide

## 📋 Overview

OpenRouter is an excellent alternative to OpenAI that provides access to multiple AI models including Claude, GPT-4, and many others. This guide shows you how to integrate OpenRouter API into your Medical Avatar System.

## 🚀 Quick Setup

### Step 1: Get OpenRouter API Key

1. **Go to OpenRouter**
   - Visit: https://openrouter.ai/
   - Click "Sign Up" or "Login"

2. **Create API Key**
   - Go to your dashboard
   - Click "API Keys" in the sidebar
   - Click "Create API Key"
   - Name it "Medical Avatar System"
   - Copy the key (starts with `sk-or-`)

3. **Add to Your Project**
   ```bash
   # Run setup script
   python setup_api_keys.py
   
   # Edit .env file and add:
   OPENROUTER_API_KEY=sk-or-your-actual-key-here
   ```

### Step 2: Test Integration

```bash
# Test your setup
python quick_test.py

# Run the application
python app_simple.py
```

## 🎯 Available Models

OpenRouter gives you access to many AI models. You can change the model in `api_services.py`:

### Popular Models:
- `anthropic/claude-3.5-sonnet` - Claude 3.5 Sonnet (recommended)
- `anthropic/claude-3-opus` - Claude 3 Opus (most powerful)
- `openai/gpt-4` - GPT-4
- `openai/gpt-4-turbo` - GPT-4 Turbo
- `google/gemini-pro` - Google Gemini Pro
- `meta-llama/llama-2-70b-chat` - Llama 2 70B

### Change Model:
Edit `api_services.py` line with the model name:
```python
'model': 'anthropic/claude-3.5-sonnet',  # Change this to any model
```

## 💰 Pricing Comparison

| Model | OpenRouter Cost | OpenAI Cost |
|-------|----------------|-------------|
| Claude 3.5 Sonnet | $3.00/1M tokens | N/A |
| GPT-4 | $15.00/1M tokens | $30.00/1M tokens |
| GPT-4 Turbo | $10.00/1M tokens | $10.00/1M tokens |

**OpenRouter is often cheaper!**

## 🔧 Advanced Configuration

### Custom Model Selection
You can dynamically select models based on your needs:

```python
def analyze_medical_text(self, text: str, model: str = 'anthropic/claude-3.5-sonnet') -> Optional[Dict]:
    """Analyze medical text using OpenRouter API with custom model"""
    try:
        url = "https://openrouter.ai/api/v1/chat/completions"
        headers = {
            'Authorization': f'Bearer {self.config.OPENROUTER_API_KEY}',
            'Content-Type': 'application/json',
            'HTTP-Referer': 'https://medical-avatar-system.com',
            'X-Title': 'Medical Avatar System'
        }
        
        payload = {
            'model': model,  # Dynamic model selection
            'messages': [
                {
                    'role': 'system',
                    'content': 'You are a medical AI assistant...'
                },
                {
                    'role': 'user',
                    'content': text
                }
            ],
            'max_tokens': 500,
            'temperature': 0.3
        }
        
        response = self.session.post(url, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        
        result = response.json()
        return {
            'analysis': result['choices'][0]['message']['content'],
            'model': f'openrouter-{model}'
        }
        
    except requests.RequestException as e:
        logger.error(f"OpenRouter API error: {e}")
        return None
```

### Model-Specific Prompts
Different models work better with different prompts:

```python
# Claude models work well with detailed prompts
claude_prompt = """You are a medical AI assistant. Analyze the following medical text and provide:
1. Key symptoms identified
2. Potential conditions
3. Severity assessment
4. Recommended next steps
5. Medical insights

Text: {text}"""

# GPT models work well with concise prompts
gpt_prompt = """Analyze this medical text for symptoms, conditions, and severity: {text}"""
```

## 🎮 Testing OpenRouter Integration

### Test 1: Basic Analysis
1. Add your OpenRouter API key to `.env`
2. Run: `python app_simple.py`
3. Go to patient avatar page
4. Add a medical report
5. Check for AI analysis results

### Test 2: Model Comparison
You can test different models by changing the model name in `api_services.py`:

```python
# Test Claude 3.5 Sonnet
'model': 'anthropic/claude-3.5-sonnet'

# Test GPT-4
'model': 'openai/gpt-4'

# Test Gemini Pro
'model': 'google/gemini-pro'
```

### Test 3: API Validation
```bash
# Test API configuration
python test_api_setup.py

# Check API status
curl http://localhost:5000/api/validate_api_keys
```

## 🔍 Troubleshooting

### Common Issues:

#### 1. "OpenRouter API error"
**Solutions:**
- Check API key format (should start with `sk-or-`)
- Verify you have credits in your OpenRouter account
- Check if the model name is correct

#### 2. "Model not found"
**Solutions:**
- Check the model name spelling
- Verify the model is available on OpenRouter
- Try a different model

#### 3. "Rate limit exceeded"
**Solutions:**
- Check your usage in OpenRouter dashboard
- Add more credits to your account
- Wait a few minutes and try again

### Debug Steps:
1. **Check API Key**: Verify it starts with `sk-or-`
2. **Test Model**: Try a different model name
3. **Check Credits**: Ensure you have credits in OpenRouter
4. **Check Logs**: Look at Flask application logs
5. **Test Simple**: Try with a basic prompt first

## 📊 Monitoring Usage

### Check OpenRouter Dashboard:
1. Go to https://openrouter.ai/
2. Login to your account
3. Check "Usage" tab
4. Monitor costs and usage

### API Response Monitoring:
```python
# Add this to your API calls for debugging
print(f"Model used: {result.get('model', 'unknown')}")
print(f"Tokens used: {result.get('usage', {}).get('total_tokens', 0)}")
```

## 🚀 Advanced Features

### 1. Model Selection Based on Task
```python
def get_optimal_model(task_type: str) -> str:
    """Select the best model for the task"""
    models = {
        'medical_analysis': 'anthropic/claude-3.5-sonnet',
        'symptom_extraction': 'openai/gpt-4',
        'diagnosis_suggestion': 'anthropic/claude-3-opus',
        'general_medical': 'google/gemini-pro'
    }
    return models.get(task_type, 'anthropic/claude-3.5-sonnet')
```

### 2. Cost Optimization
```python
def analyze_with_cost_optimization(self, text: str) -> Optional[Dict]:
    """Analyze text with cost optimization"""
    # For short texts, use cheaper models
    if len(text) < 100:
        model = 'google/gemini-pro'  # Cheaper
    else:
        model = 'anthropic/claude-3.5-sonnet'  # Better quality
    
    return self._analyze_with_openrouter(text, model)
```

### 3. Fallback Strategy
```python
def analyze_with_fallback(self, text: str) -> Optional[Dict]:
    """Try multiple models if one fails"""
    models = [
        'anthropic/claude-3.5-sonnet',
        'openai/gpt-4',
        'google/gemini-pro'
    ]
    
    for model in models:
        try:
            result = self._analyze_with_openrouter(text, model)
            if result:
                return result
        except Exception as e:
            logger.warning(f"Model {model} failed: {e}")
            continue
    
    return None
```

## 💡 Best Practices

1. **Start with Claude 3.5 Sonnet** - Good balance of quality and cost
2. **Monitor usage** - Keep track of your API costs
3. **Use appropriate models** - Different models for different tasks
4. **Implement fallbacks** - Have backup models ready
5. **Cache responses** - Don't re-analyze the same text

## 🆘 Support

If you encounter issues:
1. Check OpenRouter documentation: https://openrouter.ai/docs
2. Verify your API key format
3. Check your account credits
4. Try a different model
5. Contact OpenRouter support if needed

---

**OpenRouter Advantages:**
- ✅ Access to multiple AI models
- ✅ Often cheaper than OpenAI
- ✅ No vendor lock-in
- ✅ Easy to switch models
- ✅ Good documentation and support

**Ready to use OpenRouter?** Follow the setup steps above and start with Claude 3.5 Sonnet for the best medical analysis results! 