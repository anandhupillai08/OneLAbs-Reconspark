#!/usr/bin/env python
import os
import sys
import uvicorn

# Change to backend directory
backend_dir = os.path.join(os.path.dirname(__file__), 'reconciler', 'backend')
os.chdir(backend_dir)
sys.path.insert(0, backend_dir)

# Run uvicorn
if __name__ == '__main__':
    uvicorn.run('api.main:app', host='127.0.0.1', port=8000, reload=False)
