export const projects = [
  {
    name: "ThermalODE",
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
    award: "Aspire2k25 · National runner-up",
    stack: "Flask · React · CodeT5",
    summary: "Engineering progress reports built from GitHub commit histories.",
    detail:
      "I used Gemini to generate training examples pairing commit messages with plain-language summaries, then fine-tuned CodeT5 on those pairs. A Flask API pulls GitHub activity into a React dashboard where managers can review summaries alongside change statistics.",
    code: "rzx01/code-report",
  },
  {
    name: "Career Compass",
    award: "Recommendation system",
    stack: "Node.js · MongoDB · React",
    summary:
      "Students can compare their skills with a target role and see what to learn next.",
    detail:
      "I combined nearest-neighbor matching with content-based filtering to recommend roles from assessment responses and interests. The dashboard compares each role’s requirements with the student’s current skills to build a learning roadmap.",
    code: "rzx01/career-compass",
  },
];

// Public work beyond the four houses. Keep descriptions project-level unless
// the individual contribution is documented.
export const archive = [
  [
    "ResuMate",
    "priyalljain/ResuMate",
    "Python · SBERT · Gradio",
    "Built for the Redrob AI Hackathon, ResuMate ranks 100,000+ candidate records offline. It reads one record at a time and keeps a shortlist in a bounded heap, so only the strongest matches go through the more expensive SBERT comparison. The dashboard explains each ranking.",
    "https://huggingface.co/spaces/layirp/ResuMate",
  ],
  [
    "Image Rectification",
    "saket-sontakke/Image-Rectification-App",
    "Computer vision",
    "A browser scanner straightens angled photos of whiteboards and documents. A homography maps the four corners onto a rectangle, correcting perspective without a trained model. At our professor’s request, we shared the tool for use at our university.",
    "https://cv-mini-project-image-rectification.vercel.app/",
  ],
  [
    "Severance",
    "rzx01/severance",
    "Java · libGDX · Tiled",
    "In this top-down cyber dungeon, players talk to characters to unlock rooms and fight waves of orcs and skeletons. I built the combat and enemy health systems, keeping hits, health bars and animations in sync. Six enemy types share a BaseEnemy class but have different health and damage values.",
  ],
  [
    "OSINT · Browsing Behavior",
    "rzx01/osint",
    "Python · Pandas · scikit-learn",
    "Which browsing sessions follow similar patterns, and which stand out? The pipeline turns clicks, scroll depth and session length into features. K-means groups similar sessions, DBSCAN flags outliers and PCA makes the clusters easier to visualize.",
  ],
  [
    "Real-Time Sign Language Detection",
    "taha-k101/Sign_Language_Detection",
    "OpenCV · MediaPipe · TensorFlow",
    "1st Place – Best Python Project 2024 among 600+ students. The system converts signs from live webcam video into text in real time. MediaPipe tracks hand, face and body landmarks, and an LSTM reads their movement across frames.",
  ],
  [
    "Adobe India Hackathon 2025",
    "taha-k101/Adobe-India-Hackathon25",
    "Python · PDF processing",
    "The Connecting the Dots challenge had two parts. The first was to extract a structured outline from a PDF. The second was to rank sections across documents for a reader’s specific task.",
  ],
  [
    "Car Rental Database",
    "taha-k101/Car_Rental_Database_System",
    "Node.js · MySQL",
    "A web app for managing customers, reservations and payments using SQL triggers and stored procedures.",
  ],
  [
    "Forage Midas",
    "taha-k101/forage-midas",
    "Java · Backend",
    "A Java backend project for the JPMorgan Chase Forage hackathon. The Midas Core codebase models transactions and user balances, with tests for transaction processing and balance queries.",
  ],
  [
    "Hello, World!",
    "taha-k101/Portfolio",
    "Astro · TypeScript",
    "This portfolio pairs a hand-coded pixel village with a quick view. Both use the same project data and support keyboard navigation.",
  ],
].map(([name, code, stack, summary, demo]) => ({
  name,
  code,
  stack,
  summary,
  demo,
}));
