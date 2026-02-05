const API_URL = "https://gmail-tagger.onrender.com/analyze";

async function applyVibeTags() {
    // Selects list items (.bog) and the open email header (.hP)
    const subjects = document.querySelectorAll('.bog:not([data-vibe-checked]), .hP:not([data-vibe-checked])');

    for (let subject of subjects) {
        subject.setAttribute('data-vibe-checked', 'processing');
        const cleanText = subject.textContent.trim();
        if (!cleanText) continue;

        try {
            const response = await fetch(API_URL, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ text: cleanText })
            });
            const data = await response.json();
            
            if (!subject.querySelector('.vibe-badge')) {
                injectBadge(subject, data.vibe);
            }
            subject.setAttribute('data-vibe-checked', 'true');
        } catch (err) {
            subject.removeAttribute('data-vibe-checked');
        }
    }
}

function injectBadge(element, vibe) {
    const badge = document.createElement('span');
    badge.className = 'vibe-badge';
    badge.innerText = vibe.toUpperCase();
    
    const colors = {
        "REMINDER": "#E67E22",           // Deep Orange
        "JOBS": "#2c3e50",               // Midnight Blue
        "EVENT": "#0097e6",              // Bright Blue
        "WHOLESOME": "#2ecc71",          // Green
        "FRIENDLY": "#9b59b6",           // Purple
        "PASSIVE-AGGRESSIVE": "#e74c3c",  // Red
        "NEUTRAL": "#7F8C8D"             // Gray
    };

    const bgColor = colors[vibe.toUpperCase()] || "#7F8C8D";

    Object.assign(badge.style, {
        marginLeft: "12px",
        padding: "2px 10px",
        borderRadius: "12px",
        fontSize: "10px",
        fontWeight: "bold",
        color: "white",
        backgroundColor: bgColor,
        display: "inline-block",
        fontFamily: "Google Sans, Roboto, Arial, sans-serif",
        verticalAlign: "middle",
        boxShadow: "0 1px 2px rgba(0,0,0,0.1)"
    });

    element.appendChild(badge);
}

const observer = new MutationObserver(() => {
    clearTimeout(window.vibeTimer);
    window.vibeTimer = setTimeout(applyVibeTags, 500);
});

observer.observe(document.body, { childList: true, subtree: true });
applyVibeTags();