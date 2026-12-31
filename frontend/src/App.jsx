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
    <svg
      viewBox="0 0 50 50"
      className="home-symbol"
      xmlns="http://www.w3.org/2000/svg"
    >
      {/* Vintage house */}
      {/* Vintage house roof */}
      <path
        d="M7 23 L25 7 L43 23"
        fill="none"
        stroke="#233F68"
        strokeWidth="4"
        strokeLinecap="round"
        strokeLinejoin="round"
      />

      {/* Small dark chimney */}
      <rect
        x="13"
        y="8"
        width="5"
        height="12"
        fill="#233F68"
      />
      <path
        d="M12 21 V42 H38 V21 L25 10 Z"
        fill="#233F68"
      />

      {/* Door */}
      <rect
        x="20"
        y="28"
        width="10"
        height="14"
        rx="1"
        fill="#F8F5EC"
      />

      {/* Golden door knob */}
      <circle
        cx="28"
        cy="35"
        r="1.5"
        fill="#D5A642"
      />
    </svg>
  );
}

function AntiqueCompass() {
  return (
    <svg
      viewBox="0 0 300 300"
      className="antique-compass"
      role="img"
      aria-label="Elegant vintage navy and gold compass with four ornate needles and a tiny central person silhouette"
      xmlns="http://www.w3.org/2000/svg"
    >
      {/* Outer antique gold circle */}
      <circle
        cx="150"
        cy="150"
        r="140"
        fill="#F8F5EC"
        stroke="#B58A36"
        strokeWidth="4"
      />

      {/* Second inner circle */}
      <circle
        cx="150"
        cy="150"
        r="130"
        fill="none"
        stroke="#233F68"
        strokeWidth="1.5"
      />

      {/* Delicate inner gold circle */}
      <circle
        cx="150"
        cy="150"
        r="118"
        fill="none"
        stroke="#D5A642"
        strokeWidth="0.8"
        opacity="0.65"
      />

      {/* Vintage decorative ticks */}
      {Array.from({ length: 32 }, (_, i) => {
        const angle = (i * 360) / 32;
        const major = i % 4 === 0;

        return (
          <line
            key={i}
            x1="150"
            y1={major ? 17 : 21}
            x2="150"
            y2={major ? 29 : 25}
            stroke={major ? "#B58A36" : "#233F68"}
            strokeWidth={major ? 2 : 0.8}
            transform={`rotate(${angle} 150 150)`}
          />
        );
      })}

      {/* Cardinal directions */}
      <g
        fontFamily="Georgia, serif"
        fontSize="18"
        fontWeight="bold"
        fill="#172B4D"
        textAnchor="middle"
      >
        <text x="150" y="53">N</text>
        <text x="247" y="156">E</text>
        <text x="150" y="257">S</text>
        <text x="53" y="156">W</text>
      </g>

      {/* Ornate four-point compass rose */}
      <g
        fill="#233F68"
        stroke="#B58A36"
        strokeWidth="1.3"
        strokeLinejoin="round"
      >
        {/* North needle */}
        <path d="
          M150 67
          L157 119
          L150 111
          L143 119
          Z
        "/>

        {/* South needle */}
        <path d="
          M150 233
          L143 181
          L150 189
          L157 181
          Z
        "/>

        {/* East needle */}
        <path d="
          M233 150
          L181 143
          L189 150
          L181 157
          Z
        "/>

        {/* West needle */}
        <path d="
          M67 150
          L119 157
          L111 150
          L119 143
          Z
        "/>
      </g>

      {/* Gold detailing inside the compass needles */}
      <g
        fill="#D5A642"
        stroke="#D5A642"
        strokeWidth="0.7"
      >
        <path d="M150 74 L152 112 L150 106 L148 112 Z"/>
        <path d="M150 226 L148 188 L150 194 L152 188 Z"/>
        <path d="M226 150 L188 148 L194 150 L188 152 Z"/>
        <path d="M74 150 L112 152 L106 150 L112 148 Z"/>
      </g>

      {/* Tiny central medallion */}
      <circle
        cx="150"
        cy="150"
        r="16"
        fill="#F8F5EC"
        stroke="#B58A36"
        strokeWidth="2"
      />

      {/* Fine inner medallion ring */}
      <circle
        cx="150"
        cy="150"
        r="12"
        fill="none"
        stroke="#233F68"
        strokeWidth="0.8"
      />

      {/* Tiny person silhouette */}
      <circle
        cx="150"
        cy="146"
        r="3"
        fill="#233F68"
      />

      <path
        d="
          M144 156
          C144 151 146 150 150 150
          C154 150 156 151 156 156
          Q150 159 144 156
          Z
        "
        fill="#233F68"
      />

      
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
    a: "The assistant can answer FriendSuggest questions. Optional Gemini configuration enables open-ended AI conversations.",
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

function BenchmarkPanel({ datasetSize, userId, apiBaseUrl }) {
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [animated, setAnimated] = useState(false);

  async function loadBenchmark() {
    const selectedUserId = userId.trim();

    if (!selectedUserId) {
      setError("Please enter your User ID in the search form first.");
      return;
    }

    setLoading(true);
    setError("");
    setResults(null);
    setAnimated(false);

      try {
      console.log("Benchmark API URL:", `${apiBaseUrl}/benchmark/run`);

      const response = await apiFetch(`${apiBaseUrl}/benchmark/run`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          dataset_size: Number(datasetSize),
          user_id: selectedUserId,
        }),
      });

      const data = await parseApiResponse(response);

      if (!response.ok) {
        throw new Error(
          typeof data.detail === "string"
            ? data.detail
            : "Unable to run the live benchmark."
        );
      }

      setResults(data);

      setTimeout(() => {
        setAnimated(true);
      }, 100);

    } catch (err) {
      console.error("Live benchmark error:", err);
      setError(
        `Backend connection failed: ${err.message}. Check the browser console for details.`
      );
    } finally {
      setLoading(false);
    }
  }

  function formatValue(value, digits = 4) {
    if (value === null || value === undefined) return "N/A";

    return Number(value).toLocaleString("en-IN", {
      maximumFractionDigits: digits,
    });
  }

  function formatMetric(value, unit) {
    if (unit === "latency") return `${formatValue(value, 5)} ms`;
    if (unit === "memory") return `${formatValue(value, 6)} MB`;
    return formatValue(value, 0);
  }

  const naive = results?.algorithms?.naive;
  const optimized = results?.algorithms?.optimized;

  const metrics = [
    {
      key: "average_latency_ms",
      title: "Average execution time",
      unit: "latency",
    },
    {
      key: "users_examined",
      title: "Users examined",
      unit: "count",
    },
    {
      key: "edges_examined",
      title: "Edges examined",
      unit: "count",
    },
    {
      key: "peak_additional_memory_mb",
      title: "Peak additional traced memory",
      unit: "memory",
    },
  ];

  return (
    <section className="benchmark-panel">
      <p className="eyebrow">LIVE PERFORMANCE ANALYSIS</p>

      <h2>Naive vs Optimized BFS</h2>

      <p className="benchmark-subtitle">
        Run both algorithms for User ID{" "}
        <strong>{userId.trim() || "Not entered"}</strong> using the{" "}
        {Number(datasetSize).toLocaleString("en-IN")}-user dataset.
      </p>

      <button
        className="primary-button"
        type="button"
        onClick={loadBenchmark}
        disabled={loading}
      >
        {loading ? "Running Benchmark..." : "Run Live Benchmark →"}
      </button>

      {loading && (
        <p className="search-message">
          Running both algorithms and measuring their performance. Please wait...
        </p>
      )}

      {error && (
        <p className="search-message" role="alert">
          {error}
        </p>
      )}

      {results && naive && optimized && (
        <>
          <div className="benchmark-details">
            <div className="benchmark-detail-card">
              <small>Selected User ID</small>
              <strong>{results.user_id}</strong>
            </div>

            <div className="benchmark-detail-card">
              <small>Dataset Size</small>
              <strong>
                {Number(results.dataset_users).toLocaleString("en-IN")}
              </strong>
            </div>

            <div className="benchmark-detail-card">
              <small>Benchmark Repetitions</small>
              <strong>{results.repetitions}</strong>
            </div>

            <div className="benchmark-detail-card">
              <small>Recommendations Generated</small>
              <strong>{results.recommendation_count}</strong>
            </div>

            <div className="benchmark-detail-card">
              <small>Measured Speedup</small>
              <strong>{formatValue(results.speedup, 2)}×</strong>
            </div>

            <div className="benchmark-detail-card">
              <small>Correctness Verification</small>
              <strong>
                {results.results_match ? "Passed ✓" : "Mismatch ✗"}
              </strong>
            </div>
          </div>

          <div className="benchmark-legend">
            <span>
              <i style={{ background: "#C99A4A" }} />
              Naive Algorithm
            </span>

            <span>
              <i style={{ background: "#315C83" }} />
              Optimized BFS
            </span>
          </div>

          <div className="benchmark-chart">
            {metrics.map((metric) => {
              const naiveValue = Number(naive[metric.key]);
              const optimizedValue = Number(optimized[metric.key]);

              const maximum = Math.max(
                naiveValue,
                optimizedValue,
                0.000001
              );

              return (
                <div className="benchmark-metric" key={metric.key}>
                  <div className="benchmark-metric-title">
                    {metric.title}
                  </div>

                  <div className="benchmark-bars">
                    {[
                      {
                        label: "Naive",
                        value: naiveValue,
                        type: "naive",
                      },
                      {
                        label: "Optimized",
                        value: optimizedValue,
                        type: "optimized",
                      },
                    ].map((item) => (
                      <div className="benchmark-bar-row" key={item.type}>
                        <span className="benchmark-bar-label">
                          {item.label}
                        </span>

                        <div className="benchmark-bar-track">
                          <div
                            className={`benchmark-bar ${item.type}`}
                            style={{
                              width: animated
                                ? `${
                                    item.value > 0
                                      ? Math.max(
                                          (item.value / maximum) * 100,
                                          0.5
                                        )
                                      : 0
                                  }%`
                                : "0%",
                            }}
                          />
                        </div>

                        <span className="benchmark-value">
                          {formatMetric(item.value, metric.unit)}
                        </span>
                      </div>
                    ))}
                  </div>
                </div>
              );
            })}
          </div>

          <p className="benchmark-note">
            These measurements are generated live for the selected user and
            dataset. Execution time is the average across the displayed
            repetitions. Memory is peak additional traced Python allocation,
            not total process RAM. Users and edges examined are backend
            work counters.
          </p>
        </>
      )}
    </section>
  );
}

function ConnectionPerson({ side, shirtColor }) {
  const isRight = side === "right";

  return (
    <svg viewBox="0 0 160 100" className={`person-icon person-${side}`} aria-hidden="true">
      <g transform={isRight ? "translate(160 0) scale(-1 1)" : undefined}>
        <circle cx="30" cy="24" r="15" fill="#E7C18A" stroke="#D5AA73" strokeWidth="1.4" />
        <path d="M5 100V78c0-19 10-30 25-30s25 11 25 30v17q0 7-7 7H12q-7 0-7-7Z" fill={shirtColor} />
        <path d="M43 62 121 70" fill="none" stroke={shirtColor} strokeWidth="18" strokeLinecap="round" />
        <path d="m108 69 13 1" fill="none" stroke="#F8F5EC" strokeWidth="20" />
        <circle className="handshake-hand" cx="133" cy="70" r="11" fill="#E6B787" stroke="#805B3C" strokeWidth="1.5" />
      </g>
    </svg>
  );
}

function HandshakeIllustration({ phase }) {
  return (
    <div className={`handshake-scene ${phase}`}>
      <ConnectionPerson side="left" shirtColor="#315C83" />
      <ConnectionPerson side="right" shirtColor="#D5A642" />
      <p>{phase === "searching" ? "Looking for your people…" : "Your connections are here."}</p>
    </div>
  );
}

function BFSAnimation({ searchResults }) {
  const directFriends = searchResults?.first_degree || [];
  const recommendations = searchResults?.second_degree || [];

  return (
    <section className="bfs-visual">
      <p className="eyebrow">TWO-HOP NETWORK EXPLORATION</p>
      <h3>How BFS explores your network</h3>

      <HandshakeIllustration phase={searchResults ? "found" : "searching"} />

      <div className="bfs-network">
        <div
          className="bfs-node root"
          style={{ animationDelay: "0s" }}
        >
          You
        </div>

        {directFriends.slice(0, 5).map((friend, index) => (
          <div
            className="bfs-node direct"
            key={`direct-${friend.user_id}`}
            style={{ animationDelay: `${0.35 + index * 0.2}s` }}
            title={`Direct connection: ${friend.user_id}`}
          >
            {friend.user_id}
          </div>
        ))}

        {recommendations.slice(0, 5).map((friend, index) => (
          <div
            className="bfs-node recommended"
            key={`recommended-${friend.user_id}`}
            style={{ animationDelay: `${1.2 + index * 0.2}s` }}
            title={`${friend.mutual_friends} mutual friends`}
          >
            {friend.user_id}
          </div>
        ))}
      </div>

      <p className="bfs-status">
        {searchResults
          ? `Showing ${Math.min(directFriends.length, 5)} direct connections and ${Math.min(recommendations.length, 5)} recommendations from your results.`
          : "Exploring direct connections and their connections..."}
      </p>
    </section>
  );
}

const configuredApiUrl = import.meta.env.VITE_API_URL?.trim();

const API_BASE_URL = import.meta.env.DEV
  ? "/api"
  : configuredApiUrl || "https://friendsuggest.vercel.app";

async function apiFetch(url, options = {}) {
  const requestOptions = {
    ...options,
    cache: "no-store",
  };

  try {
    return await fetch(url, requestOptions);
  } catch (networkError) {
    await new Promise((resolve) => setTimeout(resolve, 500));
    try {
      return await fetch(url, requestOptions);
    } catch {
      throw new Error(
        `Could not reach the API. Verify that the frontend and backend servers are running. (${networkError.message})`
      );
    }
  }
}

async function parseApiResponse(response) {
  const text = await response.text();

  if (!text) {
    throw new Error(`API returned an empty response (HTTP ${response.status}).`);
  }

  try {
    return JSON.parse(text);
  } catch {
    const preview = text.trim().slice(0, 120);
    throw new Error(
      `API returned non-JSON content (HTTP ${response.status}): ${preview || "No response body"}`
    );
  }
}

const CHAT_UI = {
  en: {
    welcome: "Hi! Ask me about connections, mutual friends, recommendations, datasets, or BFS. Typos are okay.",
    inviteFirst: "Your connection buddy is here.",
    inviteSecond: "Ask about your network—typos won't scare me.",
    language: "Language:",
    placeholder: "Type a message...",
    thinking: "Thinking",
    send: "Send message",
    close: "Close chat",
    subtitle: "FriendSuggest quick help",
  },
  te: {
    welcome: "హలో! కనెక్షన్లు, మ్యూచువల్ ఫ్రెండ్స్, సిఫార్సులు, డేటాసెట్‌లు లేదా BFS గురించి అడగండి. టైపింగ్ తప్పులు పర్వాలేదు.",
    inviteFirst: "మీ కనెక్షన్ సహాయకుడు ఇక్కడ ఉన్నారు.",
    inviteSecond: "మీ నెట్‌వర్క్ గురించి అడగండి—టైపింగ్ తప్పులు పర్వాలేదు.",
    language: "భాష:",
    placeholder: "సందేశాన్ని టైప్ చేయండి...",
    thinking: "ఆలోచిస్తున్నాను",
    send: "సందేశం పంపండి",
    close: "చాట్ మూసివేయండి",
    subtitle: "FriendSuggest సహాయకుడు",
  },
  hi: {
    welcome: "नमस्ते! कनेक्शन, आपसी मित्रों, सुझावों, डेटासेट या BFS के बारे में पूछें। टाइपिंग की गलतियाँ ठीक हैं।",
    inviteFirst: "आपका कनेक्शन सहायक यहाँ है।",
    inviteSecond: "अपने नेटवर्क के बारे में पूछें—टाइपिंग की गलतियाँ ठीक हैं।",
    language: "भाषा:",
    placeholder: "संदेश लिखें...",
    thinking: "सोच रहा हूँ",
    send: "संदेश भेजें",
    close: "चैट बंद करें",
    subtitle: "FriendSuggest सहायक",
  },
  ta: {
    welcome: "வணக்கம்! இணைப்புகள், பொதுவான நண்பர்கள், பரிந்துரைகள், தரவுத்தொகுப்புகள் அல்லது BFS பற்றி கேளுங்கள். தட்டச்சுப் பிழைகள் பரவாயில்லை.",
    inviteFirst: "உங்கள் இணைப்பு உதவியாளர் இங்கே இருக்கிறார்.",
    inviteSecond: "உங்கள் வலையமைப்பைப் பற்றி கேளுங்கள்—தட்டச்சுப் பிழைகள் பரவாயில்லை.",
    language: "மொழி:",
    placeholder: "செய்தியைத் தட்டச்சு செய்யுங்கள்...",
    thinking: "சிந்திக்கிறேன்",
    send: "செய்தி அனுப்பு",
    close: "உரையாடலை மூடு",
    subtitle: "FriendSuggest உதவியாளர்",
  },
  kn: {
    welcome: "ನಮಸ್ಕಾರ! ಸಂಪರ್ಕಗಳು, ಸಾಮಾನ್ಯ ಸ್ನೇಹಿತರು, ಶಿಫಾರಸುಗಳು, ಡೇಟಾಸೆಟ್‌ಗಳು ಅಥವಾ BFS ಬಗ್ಗೆ ಕೇಳಿ. ಟೈಪಿಂಗ್ ತಪ್ಪುಗಳು ಪರವಾಗಿಲ್ಲ.",
    inviteFirst: "ನಿಮ್ಮ ಸಂಪರ್ಕ ಸಹಾಯಕ ಇಲ್ಲಿದ್ದಾನೆ.",
    inviteSecond: "ನಿಮ್ಮ ನೆಟ್‌ವರ್ಕ್ ಬಗ್ಗೆ ಕೇಳಿ—ಟೈಪಿಂಗ್ ತಪ್ಪುಗಳು ಪರವಾಗಿಲ್ಲ.",
    language: "ಭಾಷೆ:",
    placeholder: "ಸಂದೇಶವನ್ನು ಟೈಪ್ ಮಾಡಿ...",
    thinking: "ಯೋಚಿಸುತ್ತಿದ್ದೇನೆ",
    send: "ಸಂದೇಶ ಕಳುಹಿಸಿ",
    close: "ಚಾಟ್ ಮುಚ್ಚಿ",
    subtitle: "FriendSuggest ಸಹಾಯಕ",
  },
};

function App() {
  const [page, setPage] = useState("home");
  const [menuOpen, setMenuOpen] = useState(false);
  const [chatOpen, setChatOpen] = useState(false);
  const [userId, setUserId] = useState("");
  const [datasetSize, setDatasetSize] = useState("1000");
  const [searchMessage, setSearchMessage] = useState("");
  const [searchResults, setSearchResults] = useState(null);
  const [searchLoading, setSearchLoading] = useState(false);
  const [benchmarkOpen, setBenchmarkOpen] = useState(false);
const [showBfsAnimation, setShowBfsAnimation] = useState(false);
const [chatInput, setChatInput] = useState("");
  const [chatLanguage, setChatLanguage] = useState("en");
  const chatText = CHAT_UI[chatLanguage] || CHAT_UI.en;
  const [isChatLoading, setIsChatLoading] = useState(false);
  const [messages, setMessages] = useState([
    { from: "bot", text: CHAT_UI.en.welcome },
  ]);
  const [openFaq, setOpenFaq] = useState(null);

  function navigate(nextPage) {
    setPage(nextPage);
    setMenuOpen(false);
    setSearchMessage("");
  }

  function changeChatLanguage(nextLanguage) {
    const nextChatText = CHAT_UI[nextLanguage] || CHAT_UI.en;
    setChatLanguage(nextLanguage);
    setMessages((old) => old.length === 1 && old[0].from === "bot"
      ? [{ ...old[0], text: nextChatText.welcome }]
      : old);
  }

  
async function submitSearch(e) {
  e.preventDefault();

  if (searchLoading || showBfsAnimation) return;

  if (!userId.trim()) {
    setSearchMessage("Please enter your User ID.");
    return;
  }

  setSearchLoading(true);
  setSearchMessage("");
  setSearchResults(null);
  setShowBfsAnimation(true);

  try {
    const response = await apiFetch(
      `${API_BASE_URL}/recommend/${encodeURIComponent(userId.trim())}?dataset_size=${datasetSize}`
    );

    const data = await parseApiResponse(response);

    if (!response.ok) {
      throw new Error(data.detail || "Unable to find recommendations.");
    }

    setSearchResults(data);

    // Let the two people finish meeting before revealing the results.
    setTimeout(() => {
      setShowBfsAnimation(false);
      setSearchMessage("Recommendations loaded successfully!");
    }, 3400);

  } catch (error) {
    setSearchMessage(
      error.message || "Could not connect to the backend."
    );
    setShowBfsAnimation(false);

  } finally {
    setSearchLoading(false);
  }
}

  async function sendChat(e) {
  e.preventDefault();

    if (!chatInput.trim() || isChatLoading) return;

  const message = chatInput.trim();
    const history = messages.slice(1).slice(-10).map((entry) => ({
      role: entry.from === "bot" ? "model" : "user",
      text: entry.text,
    }));

    while (history[0]?.role === "model") history.shift();

  setMessages((old) => [
    ...old,
    { from: "user", text: message },
  ]);

  setChatInput("");
  setIsChatLoading(true);

  try {
    const response = await apiFetch(`${API_BASE_URL}/chat`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        message,
        language: chatLanguage,
        history,
      }),
    });

    const data = await parseApiResponse(response);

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
        text: error.message || "I couldn't reply just now. Please try again.",
      },
    ]);
  } finally {
    setIsChatLoading(false);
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
    <button
      className="benchmark-toggle"
      type="button"
      onClick={() => setBenchmarkOpen((open) => !open)}
    >
      {benchmarkOpen ? "Close Benchmark ×" : "View Benchmark ↗"}
    </button>

    <div className="connections-heading">
      <p className="eyebrow">EXPLORE YOUR NETWORK</p>
      <h1>Find Your Connections</h1>
    </div>

    {benchmarkOpen && (
      <BenchmarkPanel
  datasetSize={datasetSize}
  userId={userId}
  apiBaseUrl={API_BASE_URL}
/>
    )}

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
</select>
              <button
                className="primary-button"
                type="submit"
                disabled={searchLoading || showBfsAnimation}
              >
                {searchLoading || showBfsAnimation ? "Finding Connections…" : "Find Connections →"}
              </button>
            </form>
            {searchMessage && <p className="search-message">{searchMessage}</p>}
            
{searchLoading && <p>Loading connections...</p>}

{showBfsAnimation && (
  <BFSAnimation searchResults={null} />
)}

{searchResults && !showBfsAnimation && (

  <div className="search-results">

    <HandshakeIllustration phase="found" />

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
              {["Gnana", "Suchitha", "Srihitha"].map((name) => (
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
        {!chatOpen && (
  <div className="assistant-greeting">
            {chatText.inviteFirst}
    <br />
            {chatText.inviteSecond}
  </div>
)}
        {chatOpen && (
          <section className="chat-window">
            <div className="chat-header">
              <div>
                <strong>FriendSphere Assistant</strong>
                <small>{chatText.subtitle}</small>
              </div>
              <button onClick={() => setChatOpen(false)} aria-label={chatText.close}>×</button>
            </div>
            <div className="chat-messages">
              {messages.map((message, index) => (
                <div className={`chat-message ${message.from}`} key={index}>
                  {message.text}
                </div>
              ))}
              {isChatLoading && (
                <div className="chat-message bot chat-typing" role="status">
                  {chatText.thinking}<span aria-hidden="true">…</span>
                </div>
              )}
            </div>
            <div className="chat-language">
              <label htmlFor="chat-language">{chatText.language}</label>
  <select
    id="chat-language"
    value={chatLanguage}
                onChange={(e) => changeChatLanguage(e.target.value)}
  >
    <option value="en">English</option>
    <option value="te">తెలుగు (Telugu)</option>
    <option value="hi">हिन्दी (Hindi)</option>
    <option value="ta">தமிழ் (Tamil)</option>
    <option value="kn">ಕನ್ನಡ (Kannada)</option>
  </select>
</div>
            <form className="chat-input-row" onSubmit={sendChat}>
              <input value={chatInput}
                onChange={(e) => setChatInput(e.target.value)}
                placeholder={chatText.placeholder} />
              <button type="submit" disabled={isChatLoading || !chatInput.trim()}
                aria-label={chatText.send}>➤</button>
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