
const API_BASE = "https://nexus-ai.binaradhimasha.workers.dev";

async function sendToNexusAI(message) {
  try {
    const response = await fetch(API_BASE, {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ message })
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || "AI connection failed");
    }

    return data.reply || data.response || data.answer || data.text;
  } catch (error) {
    console.error("NEXUS AI Error:", error);
    return "NEXUS AI සම්බන්ධතාවයේ දෝෂයක්: " + error.message;
  }
}
