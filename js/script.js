const app = {
    navigate: function(pageId) {
        document.querySelectorAll('.page').forEach(page => {
            page.classList.remove('active');
        });
        document.getElementById(pageId).classList.add('active');
        window.scrollTo(0, 0);
    },

    calculateRisk: async function(event) {
        event.preventDefault();
        
        const submitBtn = event.target.querySelector('button[type="submit"]');
        const originalText = submitBtn.innerText;
        submitBtn.innerText = 'Analyzing with MATLAB AI...';
        submitBtn.disabled = true;

        // Fetch values
        const payload = {
            temp: document.getElementById('temp').value,
            platelets: document.getElementById('platelets').value,
            wbc: document.getElementById('wbc').value,
            ast: document.getElementById('ast').value,
            creatinine: document.getElementById('creatinine').value
        };

        try {
            // Determine API URL based on where the site is hosted
            // If running locally (or directly from file), use localhost. Otherwise, use public server.
            const isLocal = window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1' || window.location.hostname === '';
            const apiUrl = isLocal 
                ? 'http://localhost:5000/predict' 
                : 'https://YOUR_BACKEND_NAME.onrender.com/predict'; // You will replace this later!

            // Live AI Server Integration
            const response = await fetch(apiUrl, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(payload)
            });

            if (!response.ok) {
                throw new Error('Server returned ' + response.status);
            }

            const result = await response.json();
            
            if (result.success) {
                this.renderResult(payload, result.is_ebola, result.risk_probability);
            } else {
                throw new Error(result.error || 'Unknown error occurred in MATLAB Engine');
            }

        } catch (error) {
            console.error('API Error:', error);
            alert('Live Server Error: Failed to connect to Python/MATLAB Engine. Ensure app.py is running on port 5000.\n\nError details: ' + error.message);
        } finally {
            submitBtn.innerText = originalText;
            submitBtn.disabled = false;
        }
    },

    renderResult: function(payload, isEbola, probability) {
        const riskCard = document.getElementById('risk-card');
        const abnList = document.getElementById('abnormalities-list');
        const summaryText = document.getElementById('clinical-summary-text');

        abnList.innerHTML = '';
        riskCard.className = 'risk-card';

        let riskLevel = '';
        let riskClass = '';
        let clinicalPattern = '';

        if (isEbola || probability > 70) {
            riskLevel = 'High Risk (Ebola Suspected)';
            riskClass = 'risk-high';
            clinicalPattern = `MATLAB AI Model Prediction: The clinical pattern strongly matches severe viral hemorrhagic condition with a ${probability.toFixed(1)}% confidence.`;
        } else if (probability > 30) {
            riskLevel = 'Moderate Risk';
            riskClass = 'risk-mod';
            clinicalPattern = `MATLAB AI Model Prediction: The clinical pattern shows significant hematological abnormalities consistent with possible viral infection (${probability.toFixed(1)}% confidence).`;
        } else {
            riskLevel = 'Low Risk';
            riskClass = 'risk-low';
            clinicalPattern = `MATLAB AI Model Prediction: The clinical pattern does not strongly indicate severe viral hemorrhagic fever at this time (${probability.toFixed(1)}% confidence).`;
        }

        riskCard.classList.add(riskClass);
        riskCard.innerHTML = `
            <h3>AI Prediction Output</h3>
            <div class="risk-level">${riskLevel}</div>
            <div class="risk-score">MATLAB Engine Confidence: ${probability.toFixed(2)}%</div>
        `;

        // Check values against clinical thresholds to explain the AI's driving factors
        const abnormalities = [];
        if (payload.platelets < 100000) abnormalities.push('Platelets significantly reduced');
        if (payload.ast > 100) abnormalities.push('Elevated liver enzyme levels');
        if (payload.temp >= 39) abnormalities.push('High body temperature');
        if (payload.wbc < 4000) abnormalities.push('Low white blood cell count');
        if (payload.creatinine > 1.5) abnormalities.push('Elevated creatinine levels');

        if (abnormalities.length > 0) {
            const intro = document.createElement('p');
            intro.textContent = 'Key clinical features driving this ML prediction:';
            intro.style.marginBottom = '1rem';
            intro.style.color = 'var(--text-muted)';
            abnList.appendChild(intro);

            const ul = document.createElement('ul');
            abnormalities.forEach(abn => {
                const li = document.createElement('li');
                li.textContent = abn;
                ul.appendChild(li);
            });
            abnList.appendChild(ul);
        } else {
            const intro = document.createElement('p');
            intro.textContent = 'All entered parameters fall within normal ranges. The AI detects no significant patterns.';
            intro.style.color = 'var(--risk-low)';
            abnList.appendChild(intro);
        }

        summaryText.innerHTML = `<strong>Conclusion:</strong> ${clinicalPattern}`;
        this.navigate('result');
    }
};
