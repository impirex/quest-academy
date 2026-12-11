# QUEST library login

The library treats Moodle at `https://qaintl.org/Learn` as the identity provider for students and academic staff. It never opens the Moodle database. The bridge is three PHP files we upload by FTP to `/Learn/local/questlibrary/`. They are not a Moodle plugin, so uploading them does not change Moodle itself.

The shared key lives only in `config.php` on that server and in the library server config. It is not in git. `config.example.php` shows the shape.

## Password check — `validate.php`

`POST https://qaintl.org/Learn/local/questlibrary/validate.php`

Header: `X-Quest-Key`. Body fields: `username`, `password`. POST only, at most 4KB, HTTPS only. A missing or wrong key is rejected before Moodle is asked. The password is not stored and is ignored if it arrives on the query string.

Moodle’s own login check decides the password, including its lockout. A wrong password, an unknown user, a guest, and a suspended, deleted, or unconfirmed account all produce:

```json
{"ok": false}
```

Success:

```json
{"ok": true, "id": 123, "username": "elibrarytestuser", "email": "user@qaintl.org", "firstname": "Test", "lastname": "Student"}
```

The script also stops a caller after 8 tries for the same username, or 30 tries from the same address, within 15 minutes.

## One click — `launch.php`

`https://qaintl.org/Learn/local/questlibrary/launch.php`

This is an ordinary Moodle page for someone who is already logged in. Guests are sent back to the Moodle login. The script reads the id from the current Moodle user and redirects to the library URL in `config.php`:

`https://<library>/auth/moodle?token=<token>`

The token is `base64url(json).base64url(hmac)`, valid for 120 seconds. The JSON is `uid`, `exp`, and a random `nonce`. The HMAC is SHA-256 with the shared key. The library accepts it only when the signature matches, `exp` is still in the future and no more than 120 seconds ahead, and the nonce has not been used. It then loads the person from `profile.php`. The library URL is fixed in config, so the script cannot redirect anywhere else. Until that URL is set, `launch.php` returns 404.

## Profile — `profile.php`

`POST https://qaintl.org/Learn/local/questlibrary/profile.php`

Header: `X-Quest-Key`. Body field: `id`. Same success and failure JSON as `validate.php`. There is no search and no list. This is how the library gets a name and email after a one-click login without reading the Moodle database.

## Session and roles

Either login sets an `httpOnly`, `Secure`, `SameSite=Lax` cookie for 8 hours. The library does not call Moodle again during that session, so a removal in Moodle takes effect on the next login and no later than 8 hours.

The first successful Moodle login creates a local user row keyed by the Moodle user id. A Moodle account does not grant admin access.

| Role | Who | December access |
|---|---|---|
| Student | Any valid Moodle user | Search and read |
| Library admin | A local username and password, one account per person | Upload, processing, and taxonomy review |

Library-admin passwords are hashed with bcrypt or argon2, and must be changed on first login. Those accounts never go through the PHP bridge. Google and Microsoft login are out of scope.

The Moodle address and the shared key stay in configuration, so moving Moodle does not require a code change. Login is retested after the address changes.
