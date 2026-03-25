
def inject_css():
    return '''
    <style>
    .block-container {padding-top: 1.5rem; padding-bottom: 2rem; max-width: 1250px;}
    .hero {
        padding: 1.2rem 1.4rem;
        border-radius: 24px;
        background: linear-gradient(135deg, rgba(15,23,42,0.94), rgba(30,41,59,0.88));
        border: 1px solid rgba(255,255,255,0.08);
        box-shadow: 0 24px 60px rgba(2,6,23,0.35);
        margin-bottom: 1rem;
    }
    .hero h1 {font-size: 2.2rem; margin-bottom: 0.4rem; color: white;}
    .hero p {color: #cbd5e1; line-height: 1.7;}
    .mini-card {
        border-radius: 20px;
        padding: 1rem 1rem;
        background: rgba(15,23,42,0.72);
        border: 1px solid rgba(255,255,255,0.08);
        min-height: 115px;
    }
    .rec-card {
        border-radius: 22px;
        padding: 1rem 1.1rem;
        background: linear-gradient(180deg, rgba(15,23,42,0.82), rgba(15,23,42,0.66));
        border: 1px solid rgba(255,255,255,0.08);
        margin-bottom: 0.9rem;
    }
    .score-badge {
        display: inline-block;
        border-radius: 999px;
        padding: 0.3rem 0.7rem;
        font-size: 0.82rem;
        font-weight: 700;
        background: rgba(56,189,248,0.16);
        color: #bae6fd;
        margin-bottom: 0.55rem;
    }
    .section-title {
        font-size: 1.1rem;
        font-weight: 700;
        color: white;
        margin-bottom: 0.6rem;
    }
    </style>
    '''
