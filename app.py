from fastapi import FastAPI
app=FastAPI(title='app-directory')
@app.get('/api/health')
def h(): return {'status':'ok','node':'app-directory'}
