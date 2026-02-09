
from flask import Blueprint, render_template, request, redirect, url_for
from app.models import Post
from app import db

posts_bp = Blueprint('posts', __name__)

@posts_bp.route('/create', methods=['GET','POST'])
def create_post():
    if request.method == 'POST':
        post = Post(title=request.form['title'], content=request.form['content'])
        db.session.add(post)
        db.session.commit()
        return redirect(url_for('main.home'))
    return render_template('posts/create_post.html')
