import { useState } from "react";
import "./App.css";

function SphereLogo() {
  return (
    <div className="brand">
      <svg viewBox="0 0 48 48" className="brand-icon">
        <path d="M24 5 L43 24 L24 43 L5 24 Z" fill="none" stroke="currentColor" strokeWidth="2"/>
        <path d="M24 5 L24 24 L43 24 M24 24 L5 24 M24 24 L24 43" stroke="currentColor" strokeWidth="2" fill="none"/>
        <circle cx="24" cy="5" r="4" fill="#A7B8A2"/>
        <circle cx="43" cy="24" r="4" fill="#A7B8A2"/>
        <circle cx="24" cy="43" r="4" fill="#A7B8A2"/>
        <circle cx="5" cy="24" r="4" fill="#A7B8A2"/>
        <circle cx="24" cy="24" r="5" fill="currentColor"/>
      </svg>
      <span>Friends <span className="brand-light">Sphere</span></span>
    </div>
  );
}

function App() {
  const [userId, setUserId] = useState("");
  const [recommendations, setRecommendations] = useState([]);
  const [searchedUser, setSearchedUser] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function findFriends(event) {
    event.preventDefault();

    if (!userId.trim()) {
      setError("Please enter a user ID.");
      return;
    }

    setLoading(true);
    setError("");
    setRecommendations([]);

    try {
      const response = await fetch(
        `http://127.0.0.1:8000/recommend/${encodeURIComponent(userId.trim())}`
      );
      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Unable to get recommendations.");
      }

      setRecommendations(data.recommendations);
      setSearchedUser(userId.trim());
    } catch (err) {
      setError(err.message || "Could not connect to the server.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="app">
      <header className="navbar">
        <a href="#home" className="logo-link">
          <SphereLogo />
        </a>

        <nav>
          <a href="#home">Home</a>
          <a href="#how-it-works">How it works</a>
          <a href="#find-friends">Find connections</a>
        </nav>

        <a href="#find-friends" className="nav-button">Get started</a>
      </header>

      <main>
        <section className="hero" id="home">
          <div className="hero-content">
            <p className="eyebrow">A SMARTER WAY TO CONNECT</p>
            <h1>
              Discover your next connection
              <span> with Friends Sphere.</span>
            </h1>
            <p className="hero-description">
              Every connection has a connection.
              Find people through the friendships you already share.
            </p>
            <a href="#find-friends" className="primary-button">
              Find your connections <span>→</span>
            </a>
          </div>

          <div className="network-visual">
            <div className="network-circle circle-one">A</div>
            <div className="network-circle circle-two">B</div>
            <div className="network-circle circle-three">C</div>
            <div className="network-circle circle-four">D</div>
            <div className="network-center">S</div>
            <div className="network-caption">
              <span></span> Connected through mutual friends
            </div>
          </div>
        </section>

        <section className="search-section" id="find-friends">
          <div className="section-heading">
            <p className="eyebrow">YOUR NETWORK, EXPANDED</p>
            <h2>Find your next connection.</h2>
            <p>
              Enter your user ID to discover people connected
              through your existing network.
            </p>
          </div>

          <form className="search-form" onSubmit={findFriends}>
            <label htmlFor="userId">Your user ID</label>
            <div className="search-row">
              <input
                id="userId"
                type="text"
                placeholder="Enter your user ID (e.g. 170)"
                value={userId}
                onChange={(e) => setUserId(e.target.value)}
              />
              <button type="submit" disabled={loading}>
                {loading ? "Finding..." : "Find friends →"}
              </button>
            </div>
          </form>

          {error && <p className="error-message">{error}</p>}

          {searchedUser && !error && (
            <div className="results">
              <div className="results-heading">
                <div>
                  <p className="eyebrow">PERSONALIZED RESULTS</p>
                  <h3>Connections for User {searchedUser}</h3>
                </div>
                <span className="result-count">
                  {recommendations.length} found
                </span>
              </div>

              {recommendations.length > 0 ? (
                <div className="recommendation-list">
                  {recommendations.map((person, index) => (
                    <article className="recommendation-card" key={person.user_id}>
                      <div className="rank-number">
                        {String(index + 1).padStart(2, "0")}
                      </div>
                      <div className="person-details">
                        <h4>User {person.user_id}</h4>
                        <p>
                          {person.mutual_friends} mutual{" "}
                          {person.mutual_friends === 1 ? "friend" : "friends"}
                        </p>
                      </div>
                      <span className="degree-label">2nd degree</span>
                    </article>
                  ))}
                </div>
              ) : (
                <p className="empty-message">
                  No second-degree recommendations found for this user.
                </p>
              )}
            </div>
          )}
        </section>

        <section className="how-section" id="how-it-works">
          <p className="eyebrow">HOW IT WORKS</p>
          <h2>Connections are closer than you think.</h2>
          <div className="how-grid">
            <div>
              <span>01</span>
              <h3>Enter your ID</h3>
              <p>Start with your existing network.</p>
            </div>
            <div>
              <span>02</span>
              <h3>Explore mutual friends</h3>
              <p>Discover people connected through your friends.</p>
            </div>
            <div>
              <span>03</span>
              <h3>Find new connections</h3>
              <p>See ranked recommendations based on mutual friends.</p>
            </div>
          </div>
        </section>
      </main>

      <footer>
        <SphereLogo />
        <p>Every connection has a connection.</p>
        <span>Friends Sphere © 2026</span>
      </footer>
    </div>
  );
}

export default App;
