@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard():
    return """
    <html>
    <h1>🏆 GCP Sales Dashboard</h1>
    <select id='dist'><option>distA</option><option>distB</option></select>
    <button onclick='fetchData()'>Get Rankings</button>
    <div id='results'></div>
    <script>
    async function fetchData() {
        const dist = document.getElementById('dist').value;
        const res = await fetch(`/rankings/${dist}?top_n=3`);
        const data = await res.json();
        document.getElementById('results').innerHTML = 
            data.rankings.map(r=>`<p>${r.date}: $${r.sales.toLocaleString()}</p>`).join('');
    }
    </script>
    </html>
    """
