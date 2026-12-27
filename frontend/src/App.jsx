import { useState } from "react";
import "./App.css";

function GlobeLogo() {
  return (
    <div className="brand">
      <svg viewBox="0 0 60 60" className="brand-globe">
        <circle cx="30" cy="30" r="25" fill="#233F68" stroke="#DCEBFA" strokeWidth="2" />
        <ellipse cx="30" cy="30" rx="12" ry="25" fill="none" stroke="white" strokeWidth="1.5" />
        <path d="M6 30 H54 M11 18 Q30 25 49 18 M11 42 Q30 35 49 42"
          fill="none" stroke="white" strokeWidth="1.5" />
        <circle cx="24" cy="24" r="4" fill="white" />
        <path d="M17 39 Q17 29 24 29 Q31 29 31 39Z" fill="white" />
        <circle cx="38" cy="26" r="3.5" fill="white" />
        <path d="M32 39 Q32 31 38 31 Q45 31 45 39Z" fill="white" />
      </svg>
      <span>FriendSphere</span>
    </div>
  );
}

function HomeIcon() {
  return (
    <svg viewBox="0 0 50 50" className="home-symbol">
      <path d="M8 23 L25 9 L42 23 V41 H8Z" fill="#233F68" />
      <rect x="21" y="27" width="9" height="14" rx="1" fill="#F8F5EC" />
      <circle cx="28" cy="34" r="1" fill="#D5A642" />
    </svg>
  );
}

function AntiqueCompass() {
  return (
    <svg
      viewBox="0 0 300 300"
      className="antique-compass"
      role="img"
      aria-label="Compass with North, East, South and West directions and a person at the centre"
    >
      <g fill="#172B4D" fontSize="17" fontWeight="700"
        textAnchor="middle" dominantBaseline="middle">
        <text x="150" y="25">N</text>
        <text x="275" y="150">E</text>
        <text x="150" y="275">S</text>
        <text x="25" y="150">W</text>
      </g>

      <g fill="#233F68">
        <path d="M150 48 L140 125 L150 115 L160 125Z" />
        <path d="M252 150 L175 140 L185 150 L175 160Z" />
        <path d="M150 252 L160 175 L150 185 L140 175Z" />
        <path d="M48 150 L125 160 L115 150 L125 140Z" />
      </g>

      <circle cx="150" cy="150" r="19"
        fill="#F8F5EC" stroke="#233F68" strokeWidth="2" />
      <circle cx="150" cy="143" r="5" fill="#233F68" />
      <path d="M140 163 Q141 151 150 151 Q159 151 160 163Z"
        fill="#233F68" />
    </svg>
  );
}

function RobotAssistant() {
  return (
    <svg viewBox="0 0 80 90" className="robot-art"
      role="img" aria-label="Cute astronaut robot assistant">
      <path d="M40 9 V15" stroke="#233F68" strokeWidth="2.5" />
      <circle cx="40" cy="7" r="3" fill="#DCEBFA"
        stroke="#233F68" strokeWidth="1.5" />

      <path
        d="M17 39 C17 20 26 14 40 14 C54 14 63 20 63 39
        C63 54 54 62 40 62 C26 62 17 54 17 39Z"
        fill="#F8FBFF" stroke="#233F68" strokeWidth="2.5"
      />

      <rect x="23" y="25" width="34" height="26" rx="12" fill="#DCEBFA" />
      <circle cx="33" cy="36" r="2.5" fill="#172B4D" />
      <circle cx="47" cy="36" r="2.5" fill="#172B4D" />
      <path d="M34 43 Q40 48 46 43" fill="none"
        stroke="#172B4D" strokeWidth="1.8" strokeLinecap="round" />

      <rect x="12" y="32" width="6" height="14" rx="3" fill="#5279A8" />
      <rect x="62" y="32" width="6" height="14" rx="3" fill="#5279A8" />

      <path d="M29 59 Q40 55 51 59 L55 77 Q40 83 25 77Z"
        fill="#F8FBFF" stroke="#233F68" strokeWidth="2" />
      <rect x="35" y="63" width="10" height="8" rx="2" fill="#DCEBFA" />
      <circle cx="40" cy="67" r="1.5" fill="#5279A8" />

      <path d="M28 62 L20 70 M52 62 L60 70"
        stroke="#5279A8" strokeWidth="5" strokeLinecap="round" />
      <circle cx="19" cy="71" r="3.5" fill="#DCEBFA" />
      <circle cx="61" cy="71" r="3.5" fill="#DCEBFA" />

      <path d="M30 77 L27 83 L37 83 L38 78Z" fill="#5279A8" />
      <path d="M42 78 L43 83 L53 83 L50 77Z" fill="#5279A8" />
    </svg>
  );
}

const menuItems = [
  { label: "Find Your Connections", page: "connections" },
  { label: "How It Works", page: "how" },
  { label: "Meet Our Team", page: "team" },
  { label: "Help & Support", page: "help" },
  { label: "About Us", page: "about" },
];

const faqs = [
  {
    q: "What is FriendSphere?",
    a: "FriendSphere helps you discover connections within your existing social network.",
  },
  {
    q: "How do I find my connections?",
    a: "Enter your User ID on the Find Your Connections page to explore your network.",
  },
  {
    q: "Why do I need a User ID?",
    a: "The User ID identifies your profile in the dataset used by the recommendation system.",
  },
  {
    q: "What are first-degree connections?",
    a: "These are your direct friends or immediate connections.",
  },
  {
    q: "What are second-degree connections?",
    a: "These are people connected to you through your mutual friends.",
  },
  {
    q: "What are third-degree connections?",
    a: "These are extended connections reachable through your friends' networks.",
  },
  {
    q: "Are the recommendations random?",
    a: "No. Recommendations are intended to be generated from the network data and recommendation algorithm.",
  },
  {
    q: "Can I search using a username?",
    a: "The current project search is designed to use your User ID.",
  },
  {
    q: "Is FriendSphere an AI chatbot?",
    a: "FriendSphere includes an assistant interface. Its live AI functionality will be connected through the backend.",
  },
  {
    q: "Who developed FriendSphere?",
    a: "FriendSphere is developed by our project team.",
  },
];

function BackToHome({ onClick }) {
  return (
    <button className="back-home" onClick={onClick}>
      <span>←</span> Back to Home
    </button>
  );
}
const API_BASE_URL =
  import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";
function App() {
  const [page, setPage] = useState("home");
  const [menuOpen, setMenuOpen] = useState(false);
  const [chatOpen, setChatOpen] = useState(false);
  const [userId, setUserId] = useState("");
  const [datasetSize, setDatasetSize] = useState("1000");
  const [searchMessage, setSearchMessage] = useState("");
  const [searchResults, setSearchResults] = useState(null);
  const [searchLoading, setSearchLoading] = useState(false);
  const [chatInput, setChatInput] = useState("");
  const [messages, setMessages] = useState([
    { from: "bot", text: "Hello! I'm your FriendSphere assistant. How can I help you?" },
  ]);
  const [openFaq, setOpenFaq] = useState(null);

  function navigate(nextPage) {
    setPage(nextPage);
    setMenuOpen(false);
    setSearchMessage("");
  }

  async function submitSearch(e) {
    e.preventDefault();

    if (!userId.trim()) {
      setSearchMessage("Please enter your User ID.");
      return;
    }

    setSearchLoading(true);
    setSearchMessage("");
    setSearchResults(null);

    try {
      const response = await fetch(
        `${API_BASE_URL}/recommend/${encodeURIComponent(userId.trim())}?dataset_size=${datasetSize}`
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Unable to find recommendations.");
      }

      setSearchResults(data);
      setSearchMessage("Recommendations loaded successfully!");

    } catch (error) {
      setSearchMessage(error.message || "Could not connect to the backend.");

    } finally {
      setSearchLoading(false);
    }
  }
  async function sendChat(e) {
  e.preventDefault();

  if (!chatInput.trim()) return;

  const message = chatInput.trim();

  setMessages((old) => [
    ...old,
    { from: "user", text: message },
  ]);

  setChatInput("");

  try {
    const response = await fetch(`${API_BASE_URL}/chat`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ message }),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Chat request failed.");
    }

    setMessages((old) => [
      ...old,
      { from: "bot", text: data.reply },
    ]);

  } catch (error) {
    setMessages((old) => [
      ...old,
      {
        from: "bot",
        text: "Sorry, I couldn't connect to the server. Please try again.",
      },
    ]);
  }
}

  return (
    <div className="app">
      <header className="top-header">
        {page === "home" ? (
          <button className="home-button" onClick={() => setMenuOpen(true)}
            aria-label="Open navigation menu">
            <HomeIcon />
          </button>
        ) : (
          <BackToHome onClick={() => navigate("home")} />
        )}
        <GlobeLogo />
      </header>

      {menuOpen && (
        <div className="menu-shade" onClick={() => setMenuOpen(false)}>
          <aside className="side-menu open" onClick={(e) => e.stopPropagation()}>
            <div className="menu-top">
              <span className="menu-heading">Explore FriendSphere</span>
              <button className="menu-close" onClick={() => setMenuOpen(false)}>×</button>
            </div>
            <p className="menu-caption">Every connection has a connection.</p>
            <nav className="menu-links">
              {menuItems.map((item) => (
                <button key={item.page} onClick={() => navigate(item.page)}>
                  {item.label}<span>→</span>
                </button>
              ))}
            </nav>
            <div className="menu-bottom">FriendSphere</div>
          </aside>
        </div>
      )}

      <main>
        {page === "home" && (
          <>
            <section className="hero-section">
              <div className="hero-copy">
                <p className="eyebrow">DISCOVER YOUR CIRCLE</p>
                <h1>A smarter way to connect and discover.</h1>
                <p className="hero-description">
                  Your world is more connected than you think.
                </p>
                <button className="primary-button"
                  onClick={() => navigate("connections")}>
                  Find Your Connections <span>→</span>
                </button>
              </div>
              <div className="compass-wrap">
                <div className="compass-halo" />
                <AntiqueCompass />
              </div>
            </section>

            <section className="home-intro">
              <p className="eyebrow">WELCOME TO FRIENDSPHERE</p>
              <h2>EVERY CONNECTION HAS A CONNECTION.</h2>
              <p>
                Discover the people around your network. Explore direct,
                mutual and extended connections through a smarter way of
                understanding relationships.
              </p>
              <button className="text-button" onClick={() => navigate("how")}>
                Discover how it works →
              </button>
            </section>
          </>
        )}

        {page === "connections" && (
          <section className="inner-page connections-page">
            <p className="eyebrow">EXPLORE YOUR NETWORK</p>
            <h1>Find Your Connections</h1>
            <p>Enter your User ID to discover connections across your network.</p>
            <form className="search-form" onSubmit={submitSearch}>
              <label htmlFor="user-id">User ID</label>
              <input id="user-id" value={userId}
                onChange={(e) => setUserId(e.target.value)}
                placeholder="Enter your User ID" />
                <label htmlFor="dataset-size">Select Dataset</label>

<select
  id="dataset-size"
  value={datasetSize}
  onChange={(e) => setDatasetSize(e.target.value)}
>
  <option value="1000">1,000 Users</option>
  <option value="10000">10,000 Users</option>
  <option value="50000">50,000 Users</option>
  <option value="100000">1 Lakh Users</option>
  <option value="500000">5 Lakh Users</option>
  <option value="1000000">10 Lakh Users</option>
</select>
              <button className="primary-button" type="submit">Find Connections →</button>
            </form>
            {searchMessage && <p className="search-message">{searchMessage}</p>}
            {searchLoading && <p>Loading connections...</p>}

{searchResults && (
  <div className="search-results">

    <h2>Connections for User {searchResults.user_id}</h2>

    <section className="degree-section">
      <h3>1st Degree — Direct Connections</h3>
      <p>Total: {searchResults.total_first_degree}</p>

      {searchResults.first_degree.length > 0 ? (
        <div className="connection-list">
          {searchResults.first_degree.map((friend) => (
            <div className="connection-card" key={friend.user_id}>
              <strong>User {friend.user_id}</strong>
              <span>1st Degree Connection</span>
            </div>
          ))}
        </div>
      ) : (
        <p>No direct connections found.</p>
      )}
    </section>

    <section className="degree-section">
      <h3>2nd Degree — Friend Recommendations</h3>
      <p>Total: {searchResults.total_recommendations}</p>

      {searchResults.second_degree.length > 0 ? (
        <div className="connection-list">
          {searchResults.second_degree.map((friend) => (
            <div className="connection-card" key={friend.user_id}>
              <strong>User {friend.user_id}</strong>
              <span>{friend.mutual_friends} Mutual Friends</span>
              <small>2nd Degree Connection</small>
            </div>
          ))}
        </div>
      ) : (
        <p>No second-degree recommendations found.</p>
      )}
    </section>

  </div>
)}
           <div className="degree-grid">
  <article>
    <span>01</span>
    <h3>1st Degree</h3>
    <p>Direct Friends</p>
  </article>

  <article>
    <span>02</span>
    <h3>2nd Degree</h3>
    <p>Friends of Friends</p>
  </article>
</div>
          </section>
        )}

        {page === "how" && (
          <section className="inner-page">
            <p className="eyebrow">THE PROCESS</p>
            <h1>How It Works</h1>
            <p className="page-lead">
              FriendSphere explores your social network and helps you discover
              connections beyond your immediate circle.
            </p>
            <div className="steps-grid">
              <article><span>01</span><h3>Enter Your User ID</h3><p>Start with your unique User ID.</p></article>
              <article><span>02</span><h3>Explore Your Network</h3><p>The system examines relationships in the network.</p></article>
              <article><span>03</span><h3>Discover Connections</h3><p>Explore direct, mutual and extended connections.</p></article>
            </div>
          </section>
        )}

        {page === "team" && (
          <section className="inner-page">
            <p className="eyebrow">THE PEOPLE BEHIND THE PROJECT</p>
            <h1>Meet Our Team</h1>
            <p className="page-lead">Three minds working together to build FriendSphere.</p>
            <div className="team-grid">
              {["Gnana", "Suchita", "Srihitha"].map((name) => (
                <article className="team-card" key={name}>
                  <div className="team-avatar">{name.charAt(0)}</div>
                  <h3>{name}</h3>
                </article>
              ))}
            </div>
          </section>
        )}

        {page === "help" && (
          <section className="inner-page">
            <p className="eyebrow">WE'RE HERE TO HELP</p>
            <h1>Help & Support</h1>
            <p className="page-lead">Find answers to common questions about FriendSphere.</p>
            <div className="faq-list">
              {faqs.map((faq, index) => (
                <article className={`faq-item ${openFaq === index ? "expanded" : ""}`} key={faq.q}>
                  <button onClick={() => setOpenFaq(openFaq === index ? null : index)}>
                    {faq.q}<span>{openFaq === index ? "−" : "+"}</span>
                  </button>
                  {openFaq === index && <p>{faq.a}</p>}
                </article>
              ))}
            </div>
          </section>
        )}

        {page === "about" && (
          <section className="inner-page">
            <p className="eyebrow">ABOUT FRIENDSPHERE</p>
            <h1>Every connection has a connection.</h1>
            <p className="page-lead">
              FriendSphere is a network discovery project designed to make
              relationships within a social graph easier to explore.
              By examining direct and extended connections, it helps reveal
              how people in a network are linked.
            </p>
          </section>
        )}
      </main>

      <footer className="site-footer">
        <GlobeLogo />
        <p>EVERY CONNECTION HAS A CONNECTION.</p>
        <span>© {new Date().getFullYear()} FriendSphere</span>
      </footer>

      <div className="assistant-area">
        {chatOpen && (
          <section className="chat-window">
            <div className="chat-header">
              <div>
                <strong>FriendSphere Assistant</strong>
                <small>Your virtual guide</small>
              </div>
              <button onClick={() => setChatOpen(false)} aria-label="Close chat">×</button>
            </div>
            <div className="chat-messages">
              {messages.map((message, index) => (
                <div className={`chat-message ${message.from}`} key={index}>
                  {message.text}
                </div>
              ))}
            </div>
            <form className="chat-input-row" onSubmit={sendChat}>
              <input value={chatInput}
                onChange={(e) => setChatInput(e.target.value)}
                placeholder="Type a message..." />
              <button type="submit">➤</button>
            </form>
          </section>
        )}
        <button className="robot-trigger" onClick={() => setChatOpen(!chatOpen)}
          aria-label="Open FriendSphere assistant">
          <RobotAssistant />
        </button>
      </div>
    </div>
  );
}

export default App;