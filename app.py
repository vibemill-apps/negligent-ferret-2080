import os
from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-key-change-in-production')

# ── In-memory database (slop tier) ──────────────────────────────
users = {
    "alex_cs": {
        "name": "Alex Chen",
        "headline": "CS '26 | Full-stack wannabe | Seeking study group for CS330",
        "courses": ["CS330", "MATH201", "ENG102"],
        "endorsements": ["Grace K. endorsed you for 'Python'", "Sam L. endorsed you for 'Debugging under pressure'"],
        "connections": 4,
        "profile_views": 127,
    },
    "jordan_m": {
        "name": "Jordan Miller",
        "headline": "Pre-med '25 | Biochem | Lab partner enthusiast",
        "courses": ["BIO250", "CHEM310", "PSY101"],
        "endorsements": ["Dr. Patel endorsed you for 'Lab safety'"],
        "connections": 7,
        "profile_views": 89,
    },
    "default": {
        "name": "You (Student User)",
        "headline": "Undeclared '27 | Open to study group collabs",
        "courses": ["CS101", "HIST120"],
        "endorsements": [],
        "connections": 2,
        "profile_views": 14,
    }
}

# feed_posts: list of dicts {id, author, type, content, likes, timestamp}
feed_posts = [
    {"id": 1, "author": "alex_cs", "type": "course_review", "content": "CS330 with Prof. Rao is intense but fair. Looking for 2 more to join our Sunday study session.", "likes": 3, "timestamp": "2h ago"},
    {"id": 2, "author": "jordan_m", "type": "study_group", "content": "Starting a CHEM310 exam prep group. We'll meet T/Th in the library. DM me!", "likes": 5, "timestamp": "5h ago"},
]
next_post_id = 3

current_user = "alex_cs"

# ── Routes ───────────────────────────────────────────────────────
@app.route('/')
def index():
    user = users.get(current_user, users["default"])
    return render_template('index.html', user=user, posts=feed_posts, users_lookup=users)

@app.route('/post/new', methods=['POST'])
def new_post():
    global next_post_id
    post_type = request.form.get('type', 'general')
    content = request.form.get('content', '').strip()
    if content:
        feed_posts.insert(0, {
            "id": next_post_id,
            "author": current_user,
            "type": post_type,
            "content": content,
            "likes": 0,
            "timestamp": "just now"
        })
        next_post_id += 1
    return redirect(url_for('index'))

@app.route('/like/<int:post_id>')
def like_post(post_id):
    for post in feed_posts:
        if post['id'] == post_id:
            post['likes'] += 1
            break
    return redirect(url_for('index'))

@app.route('/profile/<username>')
def profile(username):
    user = users.get(username)
    if not user:
        flash("User not found.", "error")
        return redirect(url_for('index'))
    user['profile_views'] = user.get('profile_views', 0) + 1
    user_posts = [p for p in feed_posts if p['author'] == username]
    return render_template('profile.html', user=user, posts=user_posts, users_lookup=users, profile_username=username)

@app.route('/search')
def search():
    q = request.args.get('q', '').strip()
    results = []
    if q:
        for uname, info in users.items():
            if q.lower() in info['name'].lower() or q.lower() in uname.lower() or any(q.lower() in c.lower() for c in info.get('courses', [])):
                results.append((uname, info))
    return render_template('search.html', query=q, results=results)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
# trying
# recheck this
# nudge
# tweak
