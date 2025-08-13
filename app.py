from flask import Flask, render_template, redirect, url_for, flash
from forms import RSVPForm 

app = Flask(__name__)
app.secret_key = 'supersecretkey'


@app.route('/', methods=['GET', 'POST'])
def rsvp():
    form = RSVPForm()
    if form.validate_on_submit():
        name = form.name.data
        email = form.email.data
        attending = form.will_attend.data

        if not attending:
            flash('Sorry to miss you, {}.'.format(name), 'info')
        else:
            flash('Thanks for your RSVP, {}!'.format(name), 'success')

        return redirect(url_for('rsvp'))

    return render_template('rsvp.html', form=form)


if __name__ == '__main__':
    app.run(debug=False)
