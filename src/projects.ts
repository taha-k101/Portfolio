export const projects = [
  {
    name: "ThermalODE",
    poster: "thermal",
    award: "Project winner · 2026",
    stack: "PyTorch · Numba · React",
    summary:
      "A digital twin that predicts GPU temperatures and compares scheduling strategies across computing clusters.",
    detail:
      "I modeled heat transfer with a two-mass ODE and built a React dashboard for replaying simulations. Across 443 million telemetry timesteps, the model reached a global test RMSE of 2.28°C.",
    code: "saket-sontakke/ThermalODE-A-physics-informed-simulator-for-HPC-clusters-with-dual-GPU-NVIDIA-V100-nodes",
    demo: "https://thermal-ode.vercel.app/",
    paper: "https://authors.elsevier.com/c/1oIPJ,3q5xvgrM",
  },
  {
    name: "PhishNet",
    poster: "shield",
    award: "MUFG hackathon · Runner-up",
    stack: "XGBoost · PyTorch · MediaPipe",
    summary:
      "A fraud detection system that checks text, audio and video for signs of phishing.",
    detail:
      "PhishNet checks suspicious messages, analyzes voice recordings with an XGBoost classifier and tracks facial landmarks across video frames. I integrated explanations so analysts can see what triggered a warning.",
    code: "taha-k101/MUFG-hackathon-PHISNET",
  },
  {
    name: "Automated Code Reports",
    poster: "code",
    award: "Aspire2k25 · National runner-up",
    stack: "Flask · React · CodeT5",
    summary: "Engineering progress reports built from GitHub commit histories.",
    detail:
      "I used Gemini to generate training examples pairing commit messages with plain-language summaries, then fine-tuned CodeT5 on those pairs. A Flask API pulls GitHub activity into a React dashboard where managers can review summaries alongside change statistics.",
    code: "rzx01/code-report",
  },
  {
    name: "Image Rectification",
    poster: "scan",
    award: "Shared with MIT-WPU for university use",
    stack: "TypeScript · Computer vision",
    summary:
      "A browser tool that straightens angled photos of lecture boards and documents.",
    detail:
      "We used projective geometry to map four corners onto a rectangle without training a model. At our professor’s request, we gave the tool to our university for classroom use.",
    code: "saket-sontakke/Image-Rectification-App",
    demo: "https://cv-mini-project-image-rectification.vercel.app/",
  },
];

// Public work beyond the four houses. Keep descriptions project-level unless
// the individual contribution is documented.
export const archive = [
  [
    "apipatch",
    "ApiPatch",
    "taha-k101/ApiPatch",
    "Python · LibCST · LLMs · Docker",
    "ApiPatch helps keep software integrations working when vendors change their APIs. It detects breaking changes, proposes code fixes using predefined rules and LLMs, and verifies them in isolated Docker environments.\n\nDetected all 11 documented breaking changes during a Stripe SDK upgrade and reduced incorrect repairs by 33% across 21 development trials.",
    "https://apipatch-tau.vercel.app/",
  ],
  [
    "resume",
    "ResuMate",
    "priyalljain/ResuMate",
    "Python · SBERT · Gradio",
    "Built for the Redrob AI Hackathon, ResuMate ranks 100,000+ candidate records offline. It reads one record at a time and keeps a shortlist in a bounded heap, so only the strongest matches go through the more expensive SBERT comparison. The dashboard explains each ranking.",
    "https://huggingface.co/spaces/layirp/ResuMate",
  ],
  [
    "compass",
    "Career Compass",
    "rzx01/career-compass",
    "React · Node.js · MongoDB",
    "I combined nearest-neighbor matching with content-based filtering to recommend roles from students’ interests and assessment responses. The dashboard compares their skills with job requirements to build a learning roadmap.",
  ],
  [
    "dungeon",
    "Severance",
    "rzx01/severance",
    "Java · libGDX · Tiled",
    "In this top-down cyber dungeon, players talk to characters to unlock rooms and fight waves of orcs and skeletons. I built the combat and enemy health systems, keeping hits, health bars and animations in sync. Six enemy types share a BaseEnemy class but have different health and damage values.",
  ],
  [
    "eye",
    "OSINT · Browsing Behavior",
    "rzx01/osint",
    "Python · Pandas · scikit-learn",
    "Which browsing sessions follow similar patterns, and which stand out? The pipeline turns clicks, scroll depth and session length into features. K-means groups similar sessions, DBSCAN flags outliers and PCA makes the clusters easier to visualize.",
  ],
  [
    "sign",
    "Real-Time Sign Language Detection",
    "taha-k101/Sign_Language_Detection",
    "OpenCV · MediaPipe · TensorFlow",
    "1st Place – Best Python Project 2024 among 600+ students. The system converts signs from live webcam video into text in real time. MediaPipe tracks hand, face and body landmarks, and an LSTM reads their movement across frames.",
  ],
  [
    "car",
    "Car Rental Database",
    "taha-k101/Car_Rental_Database_System",
    "Node.js · MySQL",
    "A web app for managing customers, reservations and payments using SQL triggers and stored procedures.",
  ],
].map(([poster, name, code, stack, summary, demo]) => ({
  poster,
  name,
  code,
  stack,
  summary,
  demo,
}));
