create database song_ai;
use song_ai;

create table songs(
    song_name varchar(35),
    music_director varchar(35),
    singer varchar(35),
    mood varchar(35)
);

insert into Songs values 
('Po Nee Po', 'Anirudh Ravichander', 'Mohit Chauhan', 'Sad'),
('Arabic Kuthu', 'Anirudh Ravichander', 'Anirudh Ravichander', 'Happy'),
('Munbe Vaa', 'A. R. Rahman', 'Shreya Ghoshal', 'Bored'),
('Naatu Naatu', 'M. M. Keeravani', 'Rahul Sipligunj', 'Happy'),
('Vaseegara', 'Harris Jayaraj', 'Bombay Jayashri', 'Bored'),
('Why This Kolaveri Di', 'Anirudh Ravichander', 'Dhanush', 'Sad'),
('Jolly O Gymkhana', 'Anirudh Ravichander', 'Vijay', 'Happy'),
('Ennodu Nee Irundhaal', 'A. R. Rahman', 'Sid Sriram', 'Bored'),
('Kanave Kanave', 'Anirudh Ravichander', 'Anirudh Ravichander', 'Sad'),
('Vaathi Coming', 'Anirudh Ravichander', 'Anirudh Ravichander', 'Happy');

select * from songs;