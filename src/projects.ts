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
    stack: "Multimodal AI · Explainable AI",
    summary:
      "A fraud detection system that checks text, audio and video for signs of phishing.",
    detail:
      "I integrated explanations for model decisions, reinforcement learning to tune detection thresholds and GAN-generated attack simulations to test robustness.",
    code: "taha-k101/MUFG-hackathon-PHISNET",
  },
  {
    name: "Automated Code Reports",
    award: "Aspire2k25 · National runner-up",
    stack: "Flask · React · CodeT5",
    summary: "Engineering progress reports built from GitHub commit histories.",
    detail:
      "I connected a Flask backend to the GitHub API, visualized repository activity in React and fine-tuned CodeT5 alongside a Gemini integration to turn commits into structured summaries.",
    code: "rzx01/code-report",
  },
  {
    name: "Career Compass",
    award: "Recommendation system",
    stack: "Node.js · MongoDB · React",
    summary:
      "Personalized career paths and skill recommendations based on a user’s profile.",
    detail:
      "I combined nearest-neighbor matching with content-based filtering and built the full-stack application with JWT authentication.",
    code: "rzx01/career-compass",
  },
];

// Public work beyond the four houses. Keep descriptions project-level unless
// the individual contribution is documented.
export const archive = [
  [
    "ResuMate",
    "priyalljain/ResuMate",
    "AI · Recruitment",
    "A candidate ranking pipeline for the Redrob AI Hackathon that filters résumés, scores matches and explains its rankings.",
  ],
  [
    "Image Rectification",
    "saket-sontakke/Image-Rectification-App",
    "Computer vision",
    "A browser scanner that straightens angled photos of documents and whiteboards, with OCR and PDF export.",
  ],
  [
    "Severance",
    "rzx01/severance",
    "Games · libGDX",
    "A desktop game built with libGDX. I implemented enemy health and combat logic.",
  ],
  [
    "OSINT",
    "rzx01/osint",
    "Web · Data",
    "A web project with a browser extension and data processing pipeline. My contribution focused on collecting movie streaming data.",
  ],
  [
    "Sign Language Detection",
    "taha-k101/Sign_Language_Detection",
    "Python · Computer vision",
    "Real-time sign recognition. Named Best Python Project in 2024 among 600+ students.",
  ],
  [
    "Adobe India Hackathon 2025",
    "taha-k101/Adobe-India-Hackathon25",
    "PDF processing",
    "Connecting the Dots challenged teams to extract document outlines and find relevant sections across a collection of PDFs.",
  ],
  [
    "Car Rental Database",
    "taha-k101/Car_Rental_Database_System",
    "Node.js · MySQL",
    "A web app for managing customers, reservations and payments using SQL triggers and stored procedures.",
  ],
  [
    "Midas",
    "taha-k101/forage-midas",
    "Forage · Java",
    "A backend engineering exercise from the JPMorgan Chase Advanced Software Engineering virtual program.",
  ],
  [
    "Hello, World!",
    "taha-k101/Portfolio",
    "Astro · TypeScript",
    "This portfolio pairs a hand-coded pixel village with a quick view. Both use the same project data and support keyboard navigation.",
  ],
].map(([name, code, stack, summary]) => ({ name, code, stack, summary }));
