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
