"""
How LLMs Actually Work - Interactive Demo
A visual, non-technical explanation of what happens inside ChatGPT
"""

import streamlit as st
import time

# ============================================================================
# PAGE CONFIG
# ============================================================================
st.set_page_config(
    page_title="How LLMs Actually Work",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================================
# CUSTOM CSS - Vox Colors
# ============================================================================
st.markdown("""
<style>
    /* Vox Color Palette */
    :root {
        --vox-yellow: #F6B93B;
        --vox-coral: #E55039;
        --vox-teal: #4ECDC4;
        --vox-purple: #A78BFA;
        --dark-bg: #1a1a2e;
        --card-bg: #16213e;
    }
    
    /* Main background */
    .stApp {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
    }
    
    /* GLOBAL TEXT COLOR - Make all text visible */
    .stApp, .stApp p, .stApp span, .stApp div, .stApp li, .stApp label {
        color: #FFFFFF !important;
    }
    
    .stMarkdown, .stMarkdown p {
        color: #FFFFFF !important;
    }
    
    /* Streamlit native elements */
    .stSelectbox label, .stSlider label, .stTextInput label {
        color: #FFFFFF !important;
    }
    
    .stSelectbox div[data-baseweb="select"] {
        color: #FFFFFF !important;
    }
    
    /* Tab labels */
    .stTabs [data-baseweb="tab-list"] button {
        color: #FFFFFF !important;
    }
    
    .stTabs [data-baseweb="tab-list"] button[aria-selected="true"] {
        color: #F6B93B !important;
    }
    
    /* Caption text */
    .stCaption, small, .caption {
        color: #AAAAAA !important;
    }
    
    /* Headers */
    h1 {
        color: #F6B93B !important;
        font-weight: 700 !important;
    }
    
    h2, h3 {
        color: #4ECDC4 !important;
    }
    
    h4 {
        color: #FFFFFF !important;
    }
    
    /* Cards */
    .concept-card {
        background: linear-gradient(135deg, #16213e 0%, #1a1a2e 100%);
        border: 2px solid #4ECDC4;
        border-radius: 15px;
        padding: 20px;
        margin: 10px 0;
        color: #FFFFFF;
    }
    
    .highlight-box {
        background: rgba(246, 185, 59, 0.15);
        border-left: 4px solid #F6B93B;
        padding: 15px;
        margin: 10px 0;
        border-radius: 0 10px 10px 0;
        color: #FFFFFF;
    }
    
    .highlight-box p, .highlight-box strong {
        color: #FFFFFF !important;
    }
    
    .insight-box {
        background: rgba(78, 205, 196, 0.15);
        border: 2px solid #4ECDC4;
        border-radius: 10px;
        padding: 15px;
        margin: 15px 0;
        color: #FFFFFF;
    }
    
    .insight-box p, .insight-box li, .insight-box strong {
        color: #FFFFFF !important;
    }
    
    .warning-box {
        background: rgba(229, 80, 57, 0.15);
        border-left: 4px solid #E55039;
        padding: 15px;
        margin: 10px 0;
        border-radius: 0 10px 10px 0;
        color: #FFFFFF;
    }
    
    .warning-box p, .warning-box strong {
        color: #FFFFFF !important;
    }
    
    /* Tokens */
    .token {
        display: inline-block;
        background: #4ECDC4;
        color: #1a1a2e;
        padding: 4px 8px;
        margin: 2px;
        border-radius: 5px;
        font-family: monospace;
        font-size: 14px;
        font-weight: bold;
    }
    
    .token-number {
        background: #F6B93B;
        color: #1a1a2e;
    }
    
    .token-special {
        background: #E55039;
        color: white;
    }
    
    /* Response boxes */
    .response-production {
        background: rgba(78, 205, 196, 0.15);
        border: 2px solid #4ECDC4;
        border-radius: 10px;
        padding: 20px;
        color: #FFFFFF;
    }
    
    .response-production p {
        color: #FFFFFF !important;
    }
    
    .response-budget {
        background: rgba(167, 139, 250, 0.15);
        border: 2px solid #A78BFA;
        border-radius: 10px;
        padding: 20px;
        color: #FFFFFF;
    }
    
    .response-budget p {
        color: #FFFFFF !important;
    }
    
    .response-creative {
        background: rgba(246, 185, 59, 0.15);
        border: 2px solid #F6B93B;
        border-radius: 10px;
        padding: 20px;
        color: #FFFFFF;
    }
    
    .response-creative p {
        color: #FFFFFF !important;
    }
    
    .response-chaos {
        background: rgba(229, 80, 57, 0.15);
        border: 2px solid #E55039;
        border-radius: 10px;
        padding: 20px;
        color: #FFFFFF;
    }
    
    .response-chaos p {
        color: #FFFFFF !important;
    }
    
    /* Metrics */
    .metric-card {
        background: #16213e;
        border-radius: 10px;
        padding: 15px;
        text-align: center;
        border: 1px solid #4ECDC4;
        color: #FFFFFF;
    }
    
    .metric-value {
        font-size: 2em;
        font-weight: bold;
        color: #F6B93B;
    }
    
    .metric-label {
        color: #CCCCCC;
        font-size: 0.9em;
    }
    
    /* Progress bars */
    .prob-bar {
        height: 25px;
        border-radius: 5px;
        margin: 5px 0;
    }
    
    /* Buttons */
    .stButton > button {
        background: linear-gradient(90deg, #4ECDC4 0%, #F6B93B 100%);
        color: #1a1a2e;
        font-weight: bold;
        border: none;
        border-radius: 25px;
        padding: 10px 30px;
    }
    
    .stButton > button:hover {
        background: linear-gradient(90deg, #F6B93B 0%, #4ECDC4 100%);
    }
    
    /* Slider */
    .stSlider > div > div > div {
        background: #4ECDC4;
    }
    
    /* Sidebar */
    .stSidebar, [data-testid="stSidebar"] {
        background: #16213e !important;
    }
    
    .stSidebar p, .stSidebar span, .stSidebar div {
        color: #FFFFFF !important;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Flow arrow */
    .flow-arrow {
        text-align: center;
        font-size: 2em;
        color: #4ECDC4;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# SESSION STATE
# ============================================================================
if 'page' not in st.session_state:
    st.session_state.page = 'intro'
if 'show_pipeline' not in st.session_state:
    st.session_state.show_pipeline = False

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def tokenize_text(text):
    """Simulate tokenization"""
    # Simplified tokenization for demo
    tokens = []
    words = text.replace("!", " !").replace("?", " ?").replace(".", " .").replace(",", " ,").replace("#", " # ").replace("'", " '").split()
    for word in words:
        if word.isdigit() and len(word) > 2:
            # Split long numbers
            for i in range(0, len(word), 2):
                tokens.append(word[i:i+2])
        else:
            tokens.append(word)
    return tokens

def get_response(temp, model, context):
    """Get simulated response based on settings"""
    responses = {
        ('low', 'large', 'full'): {
            'text': "I sincerely apologize for the delay with your latte order. I understand how frustrating it must be to wait 20 minutes. Let me look into this for you right away. While I check on the status, I'd like to offer you a complimentary drink on your next visit as a token of our appreciation for your patience.",
            'style': 'production',
            'emoji': '✅'
        },
        ('low', 'small', 'minimal'): {
            'text': "Sorry for the wait. I'll check on your order. Please hold.",
            'style': 'budget',
            'emoji': '💰'
        },
        ('high', 'large', 'full'): {
            'text': "Oh my goodness, 20 minutes?! That's way too long for a latte - you could have grown the coffee beans by now! 😅 I'm genuinely sorry about this. Let me hunt down that order like a caffeine-fueled detective and get you sorted ASAP. And hey, next one's on us!",
            'style': 'creative',
            'emoji': '🎨'
        },
        ('high', 'small', 'none'): {
            'text': "Latte? LATTE?! The cosmic bean juice awaits! 🌟 Twenty minutes in coffee time is like... seven dog years? Maybe? I shall summon the barista spirits! Actually wait what's an order number do those work here vibey vibes ☕✨",
            'style': 'chaos',
            'emoji': '🌪️'
        }
    }
    
    # Map inputs to keys
    temp_key = 'low' if temp < 1.0 else 'high'
    model_key = 'large' if model == "Large (70B)" else 'small'
    context_key = 'full' if context == "Full instructions" else ('minimal' if context == "Basic only" else 'none')
    
    key = (temp_key, model_key, context_key)
    
    # Find closest match
    if key in responses:
        return responses[key]
    elif temp_key == 'high':
        if model_key == 'large':
            return {
                'text': "Whoa, 20 minutes is a coffee eternity! I'm SO sorry - let me dive into this mystery. I'll get you sorted and throw in something extra for the trouble! ☕🎉",
                'style': 'creative',
                'emoji': '🎨'
            }
        else:
            return {
                'text': "Hey! Sorry bout that lol. Coffee takes time sometimes ya know? We'll figure it out! 😎",
                'style': 'chaos',
                'emoji': '🌪️'
            }
    elif context_key == 'none':
        return {
            'text': "Hello! How can I help you today?",
            'style': 'budget',
            'emoji': '❓'
        }
    else:
        return {
            'text': "I apologize for the inconvenience. Let me check on your order right away.",
            'style': 'production',
            'emoji': '✅'
        }

# ============================================================================
# PAGES
# ============================================================================

def show_intro():
    """Introduction page"""
    st.markdown("""
    <h1 style='text-align: center; font-size: 3em; margin-bottom: 0;'>🧠 How LLMs Actually Work</h1>
    <p style='text-align: center; color: #BBBBBB; font-size: 1.3em;'>What really happens when you chat with AI</p>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # The myth vs reality
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class='warning-box'>
            <h3 style='color: #E55039 !important; margin-top: 0;'>❌ What most people think</h3>
            <p style='font-size: 1.1em; color: #FFFFFF;'>"ChatGPT searches a giant database and finds the right answer"</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class='insight-box'>
            <h3 style='color: #4ECDC4 !important; margin-top: 0;'>✅ What actually happens</h3>
            <p style='font-size: 1.1em; color: #FFFFFF;'>It predicts the next word, one word at a time, really really fast</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # The scenario setup
    st.markdown("""
    <div class='highlight-box'>
        <h3 style='color: #F6B93B !important; margin-top: 0;'>☕ Let's see it in action</h3>
        <p style='font-size: 1.1em; color: #FFFFFF;'>Imagine you're building a customer support chatbot for a coffee shop.</p>
        <p style='font-size: 1.1em; color: #FFFFFF;'>A frustrated customer just sent this message:</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div style='background: #16213e; border-radius: 15px; padding: 25px; margin: 20px 0; border: 2px solid #F6B93B;'>
        <p style='color: #BBBBBB; margin-bottom: 10px;'>💬 Customer message:</p>
        <p style='font-size: 1.3em; color: #FFFFFF; margin: 0;'>
            "Hi! I ordered a latte 20 minutes ago and it still hasn't arrived. 
            My order number is #4521. I'm getting frustrated. Can you help?"
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀  See what happens inside the AI  →", use_container_width=True):
            st.session_state.page = 'pipeline'
            st.rerun()

def show_pipeline():
    """Show the processing pipeline"""
    st.markdown("<h1 style='text-align: center;'>🔍 Inside the AI's Brain</h1>", unsafe_allow_html=True)
    
    customer_message = "Hi! I ordered a latte 20 minutes ago and it still hasn't arrived. My order number is #4521. I'm getting frustrated. Can you help?"
    
    # Create tabs for each step
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "1️⃣ Breaking it down", 
        "2️⃣ What AI sees", 
        "3️⃣ Understanding meaning",
        "4️⃣ Predicting words",
        "5️⃣ The randomness dial"
    ])
    
    # ========== TAB 1: TOKENIZATION ==========
    with tab1:
        st.markdown("## Step 1: Breaking text into pieces")
        
        st.markdown("""
        <div class='highlight-box'>
            <p style='font-size: 1.1em; margin: 0;'>
                <strong>The AI can't read words like we do.</strong> It breaks everything into small pieces called "tokens" - 
                think of them like LEGO bricks that make up language.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        tokens = tokenize_text(customer_message)
        
        # Display tokens visually
        st.markdown("**Your message becomes these tokens:**")
        
        token_html = ""
        for token in tokens:
            if token.isdigit():
                token_html += f"<span class='token token-number'>{token}</span>"
            elif token in ['!', '?', '.', '#', "'"]:
                token_html += f"<span class='token token-special'>{token}</span>"
            else:
                token_html += f"<span class='token'>{token}</span>"
        
        st.markdown(f"<div style='line-height: 2.5;'>{token_html}</div>", unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Metrics
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown(f"""
            <div class='metric-card'>
                <div class='metric-value'>{len(tokens)}</div>
                <div class='metric-label'>tokens in your message</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            cost = len(tokens) * 0.00003  # Approximate GPT-4 cost
            st.markdown(f"""
            <div class='metric-card'>
                <div class='metric-value'>${cost:.4f}</div>
                <div class='metric-label'>cost to process</div>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class='metric-card'>
                <div class='metric-value'>~{len(tokens) * 50}ms</div>
                <div class='metric-label'>processing time</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown("""
        <div class='insight-box'>
            <h4 style='color: #4ECDC4 !important; margin-top: 0;'>💡 Why this matters to you</h4>
            <ul style='margin-bottom: 0;'>
                <li><strong>Cost:</strong> AI companies charge per token. More tokens = higher bill.</li>
                <li><strong>Speed:</strong> Each token needs billions of calculations. More = slower.</li>
                <li><strong>Limits:</strong> There's a maximum tokens per conversation (like a memory limit).</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # ========== TAB 2: CONTEXT ==========
    with tab2:
        st.markdown("## Step 2: What the AI actually sees")
        
        st.markdown("""
        <div class='highlight-box'>
            <p style='font-size: 1.1em; margin: 0;'>
                <strong>The AI doesn't just see your message.</strong> It sees hidden instructions (that you never see) 
                plus the entire conversation history. Every. Single. Time.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.markdown("**🔒 Hidden system instructions:**")
            st.markdown("""
            <div style='background: #1a1a2e; border: 2px solid #E55039; border-radius: 10px; padding: 15px; font-family: monospace; font-size: 0.9em;'>
                <span style='color: #E55039;'>You are a friendly support agent for Bean There Coffee Shop.</span><br><br>
                Be empathetic and helpful.<br>
                If customer is frustrated, acknowledge feelings first.<br>
                You can offer: refunds, remakes, discount code SORRY10.<br>
                Always ask for order number if not provided.
            </div>
            """, unsafe_allow_html=True)
            st.caption("~80 tokens")
        
        with col2:
            st.markdown("**💬 Your message:**")
            st.markdown(f"""
            <div style='background: #1a1a2e; border: 2px solid #4ECDC4; border-radius: 10px; padding: 15px;'>
                {customer_message}
            </div>
            """, unsafe_allow_html=True)
            st.caption("~33 tokens")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown("""
        <div class='insight-box'>
            <h4 style='color: #4ECDC4 !important; margin-top: 0;'>💡 Why this matters to you</h4>
            <ul style='margin-bottom: 0;'>
                <li><strong>The AI re-reads EVERYTHING for every response.</strong> That's why long chats get slower and more expensive.</li>
                <li><strong>The system prompt shapes the personality.</strong> Same AI, different instructions = completely different behavior.</li>
                <li><strong>"Memory" is just including old messages.</strong> If they're cut off, the AI literally forgets.</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # ========== TAB 3: ATTENTION ==========
    with tab3:
        st.markdown("## Step 3: Understanding what you mean")
        
        st.markdown("""
        <div class='highlight-box'>
            <p style='font-size: 1.1em; margin: 0;'>
                <strong>The magic moment.</strong> The AI looks at every word and asks: 
                "How does this word relate to every OTHER word?" This happens all at once, billions of times.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown("**Watch the AI connect the dots:**")
        
        connections = [
            ("frustrated", "hasn't arrived", "Cause of frustration = delayed order", "#E55039"),
            ("#4521", "order number", "This is the order to look up", "#F6B93B"),
            ("20 minutes", "still", "Duration emphasizes the wait", "#A78BFA"),
            ("Can you help", "frustrated", "This is a plea for assistance", "#4ECDC4"),
        ]
        
        for word1, word2, insight, color in connections:
            st.markdown(f"""
            <div style='background: {color}22; border-left: 4px solid {color}; padding: 15px; margin: 10px 0; border-radius: 0 10px 10px 0;'>
                <span style='color: {color}; font-weight: bold; font-size: 1.1em;'>"{word1}"</span>
                <span style='color: #CCCCCC;'> ←→ </span>
                <span style='color: {color}; font-weight: bold; font-size: 1.1em;'>"{word2}"</span>
                <br>
                <span style='color: #DDDDDD;'>→ {insight}</span>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown("""
        <div class='insight-box'>
            <h4 style='color: #4ECDC4 !important; margin-top: 0;'>💡 The breakthrough</h4>
            <p style='margin-bottom: 0; color: #FFFFFF;'>
                This "attention" mechanism is why modern AI is so good. Old AI read left-to-right like a typewriter. 
                New AI sees everything at once, like reading a whole page and understanding how all the words connect.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # ========== TAB 4: PROBABILITIES ==========
    with tab4:
        st.markdown("## Step 4: Predicting the next word")
        
        st.markdown("""
        <div class='highlight-box'>
            <p style='font-size: 1.1em; margin: 0;'>
                <strong>Here's the big secret.</strong> The AI doesn't "know" what to say. 
                It predicts "what word would probably come next?" over and over until it's done.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown("**Watch it build a response, one word at a time:**")
        
        generation_steps = [
            ("Starting...", [("I'm", 45), ("Sorry", 25), ("Oh", 15), ("Thank", 10)]),
            ("I'm", [("so", 50), ("really", 25), ("very", 15), ("truly", 10)]),
            ("I'm so", [("sorry", 75), ("glad", 10), ("happy", 8), ("excited", 5)]),
            ("I'm so sorry", [("to", 40), ("about", 35), ("for", 20), ("!", 5)]),
        ]
        
        for prefix, probs in generation_steps:
            st.markdown(f"**After: \"{prefix}\"** → What comes next?")
            
            cols = st.columns(len(probs))
            for i, (word, prob) in enumerate(probs):
                with cols[i]:
                    color = "#4ECDC4" if i == 0 else "#888"
                    st.markdown(f"""
                    <div style='text-align: center;'>
                        <div style='background: {color}; color: #1a1a2e; padding: 5px 10px; border-radius: 5px; font-weight: bold;'>{word}</div>
                        <div style='color: {color}; font-size: 0.9em;'>{prob}%</div>
                    </div>
                    """, unsafe_allow_html=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown("""
        <div class='insight-box'>
            <h4 style='color: #4ECDC4 !important; margin-top: 0;'>💡 The "hallucination" problem</h4>
            <p style='margin-bottom: 0;'>
                Because AI predicts what <em>sounds right</em> rather than what <em>is right</em>, 
                it can confidently make up facts. "Paris" comes after "capital of France" not because 
                it knows geography, but because that pattern appeared millions of times in its training.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # ========== TAB 5: TEMPERATURE ==========
    with tab5:
        st.markdown("## Step 5: The randomness dial")
        
        st.markdown("""
        <div class='highlight-box'>
            <p style='font-size: 1.1em; margin: 0;'>
                <strong>Temperature controls creativity.</strong> Should the AI always pick the most likely word? 
                Or sometimes take creative risks?
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        temp_demo = st.slider(
            "Drag to see how temperature changes the response:",
            min_value=0.0,
            max_value=2.0,
            value=0.3,
            step=0.1,
            format="%.1f"
        )
        
        if temp_demo < 0.5:
            response_text = "I sincerely apologize for the delay with your latte order. I understand how frustrating it must be to wait 20 minutes. Let me look into this for you right away."
            style_class = "response-production"
            label = "🎯 Predictable & Professional"
            description = "Low temperature = always picks the most likely word. Same input = same output every time."
        elif temp_demo < 1.2:
            response_text = "Oh no, I'm really sorry about this! 20 minutes is definitely too long. Let me check on order #4521 for you. Would you like a free drink on your next visit?"
            style_class = "response-creative"
            label = "⚖️ Balanced"
            description = "Medium temperature = natural variation. Professional but not robotic."
        else:
            response_text = "Yikes, that's a latte problems! 🙈 Twenty whole minutes?! Let me dive into the coffee matrix and hunt down that order like a caffeinated detective! Hang tight, friend!"
            style_class = "response-chaos"
            label = "🎨 Creative (maybe too creative)"
            description = "High temperature = picks unlikely words sometimes. Creative but unpredictable!"
        
        st.markdown(f"**{label}**")
        st.markdown(f"<div class='{style_class}'>{response_text}</div>", unsafe_allow_html=True)
        st.caption(description)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown("""
        <div class='insight-box'>
            <h4 style='color: #4ECDC4 !important; margin-top: 0;'>💡 When to use what</h4>
            <table style='width: 100%; color: white;'>
                <tr>
                    <td><strong>Low (0-0.3)</strong></td>
                    <td>Customer support, coding, factual answers</td>
                </tr>
                <tr>
                    <td><strong>Medium (0.5-0.8)</strong></td>
                    <td>General chat, emails, most use cases</td>
                </tr>
                <tr>
                    <td><strong>High (1.0+)</strong></td>
                    <td>Brainstorming, creative writing, jokes</td>
                </tr>
            </table>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🎮  Now try it yourself!  →", use_container_width=True):
            st.session_state.page = 'playground'
            st.rerun()

def show_playground():
    """Interactive playground"""
    st.markdown("<h1 style='text-align: center;'>🎮 Playground</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #BBBBBB;'>Crank the dials and see what happens</p>", unsafe_allow_html=True)
    
    # Customer message
    st.markdown("""
    <div style='background: #16213e; border-radius: 10px; padding: 20px; margin-bottom: 20px; border: 1px solid #4ECDC4;'>
        <p style='color: #BBBBBB; margin-bottom: 5px;'>💬 Customer message:</p>
        <p style='color: #FFFFFF; font-size: 1.1em; margin: 0;'>
            "I ordered a latte 20 minutes ago and it still hasn't arrived. Can you help?"
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Controls
    st.markdown("### ⚙️ Adjust the settings")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        temperature = st.slider(
            "🌡️ Temperature (creativity)",
            min_value=0.0,
            max_value=2.0,
            value=0.3,
            step=0.1,
            help="Low = predictable, High = creative/chaotic"
        )
    
    with col2:
        model_size = st.selectbox(
            "🧠 Model Size",
            ["Large (70B)", "Small (7B)"],
            help="Bigger = smarter but slower and more expensive"
        )
    
    with col3:
        context_level = st.selectbox(
            "📝 Instructions",
            ["Full instructions", "Basic only", "None"],
            help="How much guidance the AI has"
        )
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Quick presets
    st.markdown("**Quick presets:**")
    preset_col1, preset_col2, preset_col3, preset_col4 = st.columns(4)
    
    with preset_col1:
        if st.button("✅ Production", use_container_width=True):
            st.session_state.preset = ('0.3', 'Large (70B)', 'Full instructions')
            st.rerun()
    with preset_col2:
        if st.button("💰 Budget", use_container_width=True):
            st.session_state.preset = ('0.3', 'Small (7B)', 'Basic only')
            st.rerun()
    with preset_col3:
        if st.button("🎨 Creative", use_container_width=True):
            st.session_state.preset = ('1.5', 'Large (70B)', 'Full instructions')
            st.rerun()
    with preset_col4:
        if st.button("🌪️ Chaos", use_container_width=True):
            st.session_state.preset = ('2.0', 'Small (7B)', 'None')
            st.rerun()
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Generate response
    response_data = get_response(temperature, model_size, context_level)
    
    st.markdown("### 🤖 AI Response")
    st.markdown(f"<div class='response-{response_data['style']}'><p style='font-size: 1.1em; margin: 0;'>{response_data['text']}</p></div>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Analysis
    st.markdown("### 📊 What's happening")
    
    analysis_col1, analysis_col2, analysis_col3 = st.columns(3)
    
    with analysis_col1:
        if temperature < 0.5:
            st.success("🎯 **Low randomness**\n\nPredictable, consistent responses. Same input = same output.")
        elif temperature < 1.2:
            st.info("⚖️ **Balanced**\n\nNatural variation while staying on topic.")
        else:
            st.warning("🎲 **High randomness**\n\nCreative but may go off-script!")
    
    with analysis_col2:
        if model_size == "Large (70B)":
            st.success("🧠 **Large model**\n\nMore patterns = better at nuance, empathy, complex tasks.")
        else:
            st.info("⚡ **Small model**\n\nFaster & cheaper but simpler responses.")
    
    with analysis_col3:
        if context_level == "Full instructions":
            st.success("📋 **Full context**\n\nFollows all rules, uses discount code, stays professional.")
        elif context_level == "Basic only":
            st.info("📝 **Minimal context**\n\nKnows it's support but fewer details.")
        else:
            st.error("❓ **No context**\n\nDoesn't know it's a coffee shop bot!")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Button to summary
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("📋  See the cheat sheet  →", use_container_width=True):
            st.session_state.page = 'summary'
            st.rerun()

def show_summary():
    """Summary / Cheat sheet"""
    st.markdown("<h1 style='text-align: center;'>📋 The Cheat Sheet</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #BBBBBB;'>Save this for later</p>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # The pipeline summary
    st.markdown("### 🧠 What happens when you send a message")
    
    steps = [
        ("1️⃣", "Tokenization", "Text → small pieces", "Determines cost, speed, and limits"),
        ("2️⃣", "Context", "Add instructions + history", "What the AI 'knows' about the situation"),
        ("3️⃣", "Attention", "Connect all the words", "Understanding meaning and relationships"),
        ("4️⃣", "Generation", "Predict next word", "One word at a time, really fast"),
        ("5️⃣", "Temperature", "Pick from predictions", "How random/creative the choice is"),
    ]
    
    for num, title, short, desc in steps:
        st.markdown(f"""
        <div style='display: flex; align-items: center; margin: 10px 0; padding: 15px; background: #16213e; border-radius: 10px;'>
            <div style='font-size: 1.5em; margin-right: 15px;'>{num}</div>
            <div>
                <div style='color: #4ECDC4; font-weight: bold;'>{title}</div>
                <div style='color: #FFFFFF;'>{short}</div>
                <div style='color: #BBBBBB; font-size: 0.9em;'>{desc}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Problem solver
    st.markdown("### 🔧 Problem → Solution")
    
    problems = [
        ("AI costs too much?", "Use a smaller model, shorten prompts, limit conversation history", "#E55039"),
        ("AI is too slow?", "Smaller model, shorter prompts, less context", "#F6B93B"),
        ("AI makes stuff up?", "Lower temperature, add clear instructions, use bigger model", "#A78BFA"),
        ("AI is too robotic?", "Raise temperature slightly, add personality in instructions", "#4ECDC4"),
        ("AI goes off-topic?", "Lower temperature, add constraints in instructions", "#E55039"),
        ("AI forgets the conversation?", "Include more history (costs more), or summarize old messages", "#F6B93B"),
    ]
    
    col1, col2 = st.columns(2)
    
    for i, (problem, solution, color) in enumerate(problems):
        with col1 if i % 2 == 0 else col2:
            st.markdown(f"""
            <div style='border-left: 4px solid {color}; padding: 10px 15px; margin: 10px 0; background: {color}22; border-radius: 0 10px 10px 0;'>
                <div style='color: {color}; font-weight: bold;'>{problem}</div>
                <div style='color: #DDDDDD; font-size: 0.95em;'>{solution}</div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Key insight
    st.markdown("""
    <div class='insight-box' style='text-align: center;'>
        <h3 style='color: #4ECDC4 !important; margin-top: 0;'>🎯 The Key Insight</h3>
        <p style='font-size: 1.2em; margin-bottom: 0; color: #FFFFFF;'>
            LLMs don't <em>know</em> things. They predict what <strong>sounds right</strong> based on patterns.<br>
            That's powerful - and that's why they can be confidently wrong.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Navigation
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        if st.button("← Start over", use_container_width=True):
            st.session_state.page = 'intro'
            st.rerun()
    with col2:
        if st.button("🎮 Playground", use_container_width=True):
            st.session_state.page = 'playground'
            st.rerun()
    with col3:
        st.markdown("""
        <a href='https://www.linkedin.com/sharing/share-offsite/?url=YOUR_APP_URL' target='_blank'>
            <button style='width: 100%; padding: 10px; background: #0A66C2; color: white; border: none; border-radius: 5px; cursor: pointer;'>
                Share on LinkedIn
            </button>
        </a>
        """, unsafe_allow_html=True)

# ============================================================================
# SIDEBAR NAVIGATION
# ============================================================================
with st.sidebar:
    st.markdown("### Navigation")
    
    if st.button("🏠 Introduction", use_container_width=True):
        st.session_state.page = 'intro'
        st.rerun()
    
    if st.button("🔍 How it works", use_container_width=True):
        st.session_state.page = 'pipeline'
        st.rerun()
    
    if st.button("🎮 Playground", use_container_width=True):
        st.session_state.page = 'playground'
        st.rerun()
    
    if st.button("📋 Cheat sheet", use_container_width=True):
        st.session_state.page = 'summary'
        st.rerun()
    
    st.markdown("---")
    st.markdown("""
    <div style='color: #BBBBBB; font-size: 0.8em;'>
        Made to help people understand AI.<br>
        No jargon, just clarity.
    </div>
    """, unsafe_allow_html=True)

# ============================================================================
# MAIN ROUTING
# ============================================================================
if st.session_state.page == 'intro':
    show_intro()
elif st.session_state.page == 'pipeline':
    show_pipeline()
elif st.session_state.page == 'playground':
    show_playground()
elif st.session_state.page == 'summary':
    show_summary()
