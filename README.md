App for tracking site progress
1. Make sure that you have a free ngrok domain
2. When running the ngrok domain from the terminal it should be in the following format:
ngrok http --url=(insert url here) (insert same port number as flask app)
3. When using a new account and developer URL, remember to configure the Authtoken so that the dev URL can be used with the correct ngrok account (https://dashboard.ngrok.com/get-started/your-authtoken)

4. 2 endpoints can be used that the same time in ngrok but pooling needs to be enabled to load balance. Ideally 1 endpoint 1 tunnel

5. Google Sheet can be connected with ngrok domain and server.py

6. For timestamp data in google sheets leave them as 'text' datatype

7. There should be a folder called json_files for all the json files that is included in the gitignore file.

8. Create a .venv python 3.14.4 environment to install the different python packages required

9. Create a Google Cloud Project and create a service account and a key for that service account.
If deploying on Render, then add a secret file in environment. If deploying on Railway, store it in a Railway environment variable (GOOGLE_APPLICATION_CREDENTIALS_JSON)

## Railway access control

Set these variables on the frontend Railway service:

- `ACCESS_KEY`: shared key users enter on the sign-in page.
- `SESSION_SECRET`: a long, random secret used to sign login sessions.
- `BACKEND_URL`: URL of the backend service (NGROK URL), including its base path if needed.
- `BACKEND_API_KEY`: secret sent by the frontend service to the backend in the `X-API-Key` header.
- `SESSION_COOKIE_SECURE=true`: require HTTPS for the session cookie.

Set `API_KEY` on the backend service to the same value as the frontend's `BACKEND_API_KEY`. Do not put either key in frontend JavaScript or commit them to the repository. The frontend keeps the user signed in for up to eight hours; the shared access key is not stored in the browser after sign-in.

10. Run the server using waitress-serve --listen=(IP:Port) run:app