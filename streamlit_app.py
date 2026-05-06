let userImageBase64 = "";

// 1. IMAGE PREVIEW & COMPRESSION
function showPreview(event) {
    const file = event.target.files[0];
    if(!file) return;
    const reader = new FileReader();
    reader.onload = function(e) {
        const img = new Image();
        img.onload = function() {
            const canvas = document.createElement('canvas');
            const max = 1000;
            let w = img.width, h = img.height;
            if (w > h && w > max) { h *= max / w; w = max; }
            else if (h > max) { w *= max / h; h = max; }
            canvas.width = w; canvas.height = h;
            canvas.getContext('2d').drawImage(img, 0, 0, w, h);
            userImageBase64 = canvas.toDataURL('image/jpeg', 0.7).split(',')[1];
            document.getElementById('previewImg').src = canvas.toDataURL('image/jpeg');
            document.getElementById('previewImg').style.display = 'block';
            document.getElementById('dropZone').style.display = 'none';
            document.getElementById('selectionArea').style.display = 'block';
        };
        img.src = e.target.result;
    };
    reader.readAsDataURL(file);
}

// 2. THE CORRECTED BRAIN CONNECTOR
async function runEngine() {
    const apiKey = prompt("Paste your Gemini API Key:");
    if (!apiKey) return;

    const content = document.getElementById('resContent');
    document.getElementById('selectionArea').style.display = 'none';
    document.getElementById('resultBox').style.display = 'block';
    content.innerHTML = "<b>Step 1:</b> Analyzing Handwriting...<br><b>Step 2:</b> Calculating Careless Tax...";

    // PROMPT TUNED FOR GRADE 7 MATH
    const promptText = "You are a strict Grade 7 Math Auditor. Find 'Value Leaks' (sign errors, calculation slips). Calculate 'Careless Tax' (marks lost). Give a 'Fix' tip. Use Bold headings.";

    // THE FIXED URL (v1 instead of v1beta)
    const url = `https://generativelanguage.googleapis.com/v1/models/gemini-1.5-flash:generateContent?key=${apiKey}`;

    try {
        const response = await fetch(url, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                contents: [{
                    parts: [
                        { text: promptText },
                        { inline_data: { mime_type: "image/jpeg", data: userImageBase64 } }
                    ]
                }]
            })
        });

        const data = await response.json();
        
        if (data.error) {
            content.innerHTML = "<b>Address Error:</b> " + data.error.message;
        } else {
            const aiResponse = data.candidates[0].content.parts[0].text;
            content.innerHTML = aiResponse.replace(/\n/g, '<br>').replace(/\*\*(.*?)\*\*/g, '<b>$1</b>');
        }

    } catch (error) {
        content.innerHTML = "<b>Technical Failure:</b> Check internet connection.";
    }
}
