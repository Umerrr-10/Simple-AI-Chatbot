import	re,	sqlite3
from	flask	import	Flask,	jsonify,	redirect,	render_template,	request,	session
app	=	Flask(__name__)
app.secret_key	=	"change_this_to_a_long_random_secret"
DB	=	"database.db"
def	db():
				c	=	sqlite3.connect(DB)
				c.row_factory	=	sqlite3.Row
				return	c
def	init_db():
				c	=	db()
				c.execute("CREATE	TABLE	IF	NOT	EXISTS	admins	(id	INTEGER	PRIMARY	KEY	AUTOINCREMENT,	email	TEXT	UNIQUE	NOT	NULL)")
				c.execute("""CREATE	TABLE	IF	NOT	EXISTS	users	(
								id	INTEGER	PRIMARY	KEY	AUTOINCREMENT,	name	TEXT	NOT	NULL,
								email	TEXT	UNIQUE	NOT	NULL,	phone	TEXT,	city	TEXT)""")
				c.execute("INSERT	OR	IGNORE	INTO	admins	(email)	VALUES	(?)",	("admin@example.com",))
				c.execute("INSERT	OR	IGNORE	INTO	users	(name,	email,	phone,	city)	VALUES	(?,	?,	?,	?)",
															("Samantha",	"samantha@xyz.com",	"+923000000000",	"Madrid"))
				c.commit()
				c.close()
EMAIL_RE	=	re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE_RE	=	re.compile(r"\+\d{7,15}")
NAME_RE	=	re.compile(r"\bname\s+([A-Za-z][A-Za-z\s]*?)(?=\s+email\b|\s+phone\b|\s+city\b|$)",	re.I)
NAME_ALT_RE	=	re.compile(r"(?:add|create|insert)(?:\s+the)?(?:\s+user)?\s+([A-Za-z][A-Za-z\s]*?)\s+(?:with|having|using)\s+email",	re.I)
CITY_RE	=	re.compile(r"\bcity\s+(?:of\s+|is\s+|as\s+|to\s+)?([A-Za-z][A-Za-z\s]*?)(?=\s+(?:email|phone|name)\b|$)",	re.I)
UPDATE_RE	=	re.compile(r"(?:update|change|modify|set)\s+(.+?)(?:'s)?\s+(city|phone(?:\s+number)?|name)\s+(?:to|as)\s+(.+)",	re.I)
def	get_email(t):
				m	=	EMAIL_RE.search(t)
				return	m.group(0)	if	m	else	None
def	get_phone(t):
				m	=	PHONE_RE.search(t)
				return	m.group(0)	if	m	else	None
def	get_name(t,	email):
				m	=	NAME_RE.search(t)	or	NAME_ALT_RE.search(t)
				if	m:
								return	m.group(1).strip()
				return	email.split("@")[0].replace(".",	"	").title()	if	email	else	None
def	get_city(t):
				m	=	CITY_RE.search(t)
				return	m.group(1).strip()	if	m	else	None
def	process_command(text):
				low	=	text.lower()
				if	re.search(r"\b(list|show|view|get|display)\b.*\busers?\b",	low):
								rows	=	db().execute("SELECT	name,	email,	phone,	city	FROM	users	ORDER	BY	id").fetchall()
								if	not	rows:
												return	"No	managed	users	were	found."
								lines	=	["Name	|	Email	|	Phone	|	City"]
								for	r	in	rows:
												lines.append(f'{r["name"]}	|	{r["email"]}	|	{r["phone"]	or	"not	provided"}	|	{r["city"]	or	"not	provided"}')
								return	"\n".join(lines)
				if	re.search(r"\b(add|create|insert)\b",	low):
								email	=	get_email(text)
								if	not	email:
												return	"Please	provide	a	valid	email	address."
								name,	phone,	city	=	get_name(text,	email),	get_phone(text),	get_city(text)
								c	=	db()
								try:
												c.execute("INSERT	INTO	users	(name,	email,	phone,	city)	VALUES	(?,	?,	?,	?)",	(name,	email,	phone,	city))
												c.commit()
												return	f"User	{name}	was	added	successfully."
								except	sqlite3.IntegrityError:
												return	"A	user	with	this	email	already	exists."
								finally:
												c.close()
				if	re.search(r"\b(delete|remove|erase)\b",	low):
								email	=	get_email(text)
								if	not	email:
												return	"Please	provide	the	email	address	of	the	user	to	remove."
								c	=	db()
								cur	=	c.execute("DELETE	FROM	users	WHERE	email	=	?",	(email,))
								c.commit()
								c.close()
								return	f"User	{email}	was	removed	successfully."	if	cur.rowcount	else	f"No	user	was	found	with	email	{email}."
				if	re.search(r"\b(update|change|modify|set)\b",	low):
								m	=	UPDATE_RE.search(text)
								if	not	m:
												return	"Please	specify	what	should	be	updated.	Example:	Update	Samantha's	city	to	Cordoba."
								target,	field,	value	=	m.group(1).strip("	'\""),	m.group(2).lower(),	m.group(3).strip("	'\"")
								column	=	"phone"	if	field.startswith("phone")	else	field
								if	column	==	"phone":
												value	=	get_phone(value)	or	value.split()[0]
								target_email	=	get_email(target)
								c	=	db()
								if	target_email:
												cur	=	c.execute(f"UPDATE	users	SET	{column}	=	?	WHERE	email	=	?",	(value,	target_email))
								else:
												cur	=	c.execute(f"UPDATE	users	SET	{column}	=	?	WHERE	lower(name)	=	lower(?)",	(value,	target))
								c.commit()
								c.close()
								return	f"{target}'s	{column}	was	updated	to	{value}."	if	cur.rowcount	else	f"No	user	matching	'{target}'	was	found."
				return	"I	did	not	understand	that	command.	Try	adding,	removing,	updating,	or	listing	users."
@app.route("/",	methods=["GET",	"POST"])
def	login():
				error	=	None
				if	request.method	==	"POST":
								email	=	request.form.get("email",	"").strip().lower()
								admin	=	db().execute("SELECT	id	FROM	admins	WHERE	email	=	?",	(email,)).fetchone()
								if	admin:
												session["admin_email"]	=	email
												return	redirect("/chat")
								error	=	"This	email	is	not	authorized."
				return	render_template("login.html",	error=error)
@app.route("/chat")
def	chat():
				if	"admin_email"	not	in	session:
								return	redirect("/")
				return	render_template("chat.html")
@app.route("/send_message",	methods=["POST"])
def	send_message():
				if	"admin_email"	not	in	session:
								return	jsonify({"reply":	"Unauthorized"}),	401
				message	=	(request.get_json(silent=True)	or	{}).get("message",	"").strip()
				if	not	message:
								return	jsonify({"reply":	"Please	enter	a	command."})
				return	jsonify({"reply":	process_command(message)})
@app.route("/logout")
def	logout():
				session.clear()
				return	redirect("/")
if	__name__	==	"__main__":
				init_db()
				app.run(debug=True)
