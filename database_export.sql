BEGIN TRANSACTION;
CREATE TABLE complaints(
          id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL REFERENCES users(id),
          category TEXT NOT NULL, location TEXT NOT NULL, description TEXT NOT NULL,
          status TEXT NOT NULL DEFAULT 'Pending',
          created TEXT DEFAULT (datetime('now','localtime')));
INSERT INTO "complaints" VALUES(1,2,'Laboratory','C BLOCK','FAN PROBLE','Pending','2026-12-23 23:18:33');
INSERT INTO "complaints" VALUES(2,3,'Classroom','A-104','Projector HDMI cable loose and flickering','Resolved','2026-12-26 12:51:59');
INSERT INTO "complaints" VALUES(3,3,'Furniture','B-202','Three broken chairs near back row','In Progress','2026-12-26 12:51:59');
INSERT INTO "complaints" VALUES(4,3,'Electricity','C-108','AC power socket sparking','Pending','2026-12-26 12:51:59');
INSERT INTO "complaints" VALUES(5,3,'Internet','Main Library','WiFi disconnects every 10 minutes','In Progress','2026-12-26 12:51:59');
CREATE TABLE users(
          id INTEGER PRIMARY KEY, username TEXT UNIQUE NOT NULL,
          password TEXT NOT NULL, role TEXT NOT NULL);
INSERT INTO "users" VALUES(1,'admin','scrypt:32768:8:1$kwU72Arg59m1yQuv$e4254412c2b8a4dedd490b82c8f6ca16064d0329d80ea6674a5fe55b25e87bafaad6e31628e8a0fc831d8b2a23752337785d45e6364b31c57cb6ef89c7c2a8f5','admin');
INSERT INTO "users" VALUES(2,'FA23/BSE/046','scrypt:32768:8:1$eYeGpuBbBiHEqieQ$8a01555dcb2b9b2e3c59dc530b33c4003cbeec3c7192a7c9bbc4b68574ce887fe9de62c72e6a508c870286f7dbd42ccbf351c3472083871cc91fe7c8fdec9645','student');
INSERT INTO "users" VALUES(3,'FA23/BSE/012','scrypt:32768:8:1$kn3nYp0wj9FBi1P5$67c4ff756fd980139ecae1011831a78105964ce2c6acc9e8989e14f291add80d6e11344060afe195f67c2443f4b4d2264318d762535aacf5e905dc22c3f33fb3','student');
COMMIT;
