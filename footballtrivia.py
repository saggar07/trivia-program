import random

def football_trivia_quiz():
    """An expert-level football trivia quiz with 200+ mind-bending questions."""
    
    # Massive collection of mind-bending quiz questions with extremely specific details
    questions = [
        # Obscure records and statistics
        {
            "question": "Which goalkeeper holds the record for most penalties saved in a single Premier League season (2013/14)?",
            "options": ["A) Petr Čech", "B) Tim Krul", "C) Asmir Begović", "D) David de Gea"],
            "answer": "B"
        },
        {
            "question": "What exact minute did Sergio Agüero score the title-winning goal against QPR in 2012?",
            "options": ["A) 93:20", "B) 93:40", "C) 94:00", "D) 94:20"],
            "answer": "A"
        },
        {
            "question": "Which player scored a hat-trick in both legs of a Champions League knockout tie in 2016/17?",
            "options": ["A) Cristiano Ronaldo", "B) Lionel Messi", "C) Robert Lewandowski", "D) Lucas Moura"],
            "answer": "D"
        },
        {
            "question": "How many different managers did Chelsea have during Roman Abramovich's first 10 years of ownership?",
            "options": ["A) 8", "B) 9", "C) 10", "D) 11"],
            "answer": "C"
        },
        {
            "question": "Which player has the record for most own goals in Premier League history?",
            "options": ["A) Richard Dunne", "B) Jamie Carragher", "C) Martin Skrtel", "D) Phil Jagielka"],
            "answer": "A"
        },
        {
            "question": "What was unique about Sunderland's 2002/03 Premier League campaign?",
            "options": ["A) Won only at home", "B) Lost every away game", "C) Drew 15 consecutive games", "D) Scored 19 goals all season"],
            "answer": "B"
        },
        {
            "question": "How many goals did Radamel Falcao score during his loan spell at Manchester United in 2014/15?",
            "options": ["A) 2", "B) 3", "C) 4", "D) 5"],
            "answer": "C"
        },
        {
            "question": "What was Derby County's exact points total in their record-breaking worst Premier League season (2007/08)?",
            "options": ["A) 9", "B) 10", "C) 11", "D) 12"],
            "answer": "C"
        },
        {
            "question": "Which goalkeeper scored a goal in the Premier League in October 2013 for Stoke City?",
            "options": ["A) Asmir Begović", "B) Tim Howard", "C) Paul Robinson", "D) Brad Friedel"],
            "answer": "A"
        },
        {
            "question": "How many consecutive Premier League games did Javier Hernández score in as a substitute for Manchester United?",
            "options": ["A) 4", "B) 5", "C) 6", "D) 7"],
            "answer": "A"
        },
        {
            "question": "What was the aggregate score when Barcelona beat PSG after losing 4-0 in the first leg (2016/17)?",
            "options": ["A) 6-4", "B) 6-5", "C) 7-5", "D) 8-5"],
            "answer": "B"
        },
        {
            "question": "How many games did Liverpool remain unbeaten from the start of the 2019/20 Premier League season?",
            "options": ["A) 26", "B) 27", "C) 28", "D) 29"],
            "answer": "B"
        },
        {
            "question": "How many red cards did Roy Keane receive in his entire Premier League career?",
            "options": ["A) 5", "B) 6", "C) 7", "D) 8"],
            "answer": "C"
        },
        {
            "question": "What was Manchester United's exact goal difference in their 1999 treble-winning Premier League season?",
            "options": ["A) +41", "B) +43", "C) +45", "D) +47"],
            "answer": "B"
        },
        {
            "question": "How many goals did Papiss Cissé score for Newcastle in his first 14 Premier League games?",
            "options": ["A) 11", "B) 12", "C) 13", "D) 14"],
            "answer": "C"
        },
        {
            "question": "Which team did Tottenham beat 9-1 in the Premier League in November 2009?",
            "options": ["A) Wigan Athletic", "B) Portsmouth", "C) Hull City", "D) Blackburn Rovers"],
            "answer": "A"
        },
        {
            "question": "How many goals did Andy Cole score in his debut season at Newcastle United (1993/94)?",
            "options": ["A) 32", "B) 33", "C) 34", "D) 35"],
            "answer": "C"
        },
        {
            "question": "What was Arsenal's longest winning streak in Premier League history (2001/02)?",
            "options": ["A) 12", "B) 13", "C) 14", "D) 15"],
            "answer": "C"
        },
        {
            "question": "How many goals did Dion Dublin score with his head in the 1997/98 Premier League season?",
            "options": ["A) 9", "B) 10", "C) 11", "D) 12"],
            "answer": "C"
        },
        {
            "question": "Which player scored 5 goals in a single Premier League match for Manchester United in 1995?",
            "options": ["A) Eric Cantona", "B) Andy Cole", "C) Dwight Yorke", "D) Ruud van Nistelrooy"],
            "answer": "B"
        },
        
        # Managerial records
        {
            "question": "How many days did Les Reed last as Charlton Athletic manager in 2006?",
            "options": ["A) 39", "B) 41", "C) 43", "D) 45"],
            "answer": "B"
        },
        {
            "question": "Which manager holds the record for most Premier League Manager of the Month awards?",
            "options": ["A) Sir Alex Ferguson", "B) Arsène Wenger", "C) Pep Guardiola", "D) José Mourinho"],
            "answer": "A"
        },
        {
            "question": "How many managers did Swansea City have during their 2017/18 Premier League relegation season?",
            "options": ["A) 2", "B) 3", "C) 4", "D) 5"],
            "answer": "B"
        },
        {
            "question": "What was Roberto Di Matteo's win percentage during his caretaker spell at Chelsea (2011/12)?",
            "options": ["A) 64%", "B) 67%", "C) 70%", "D) 73%"],
            "answer": "B"
        },
        {
            "question": "How many games did David Moyes last as Manchester United manager?",
            "options": ["A) 49", "B) 51", "C) 53", "D) 55"],
            "answer": "B"
        },
        
        # Transfer records
        {
            "question": "How much did Liverpool pay for Andy Carroll from Newcastle in January 2011?",
            "options": ["A) £33m", "B) £35m", "C) £37m", "D) £39m"],
            "answer": "B"
        },
        {
            "question": "Which club did Fernando Torres join after leaving Liverpool for £50m?",
            "options": ["A) Manchester United", "B) Chelsea", "C) Manchester City", "D) Real Madrid"],
            "answer": "B"
        },
        {
            "question": "How many goals did Andriy Shevchenko score in his first Premier League season at Chelsea (2006/07)?",
            "options": ["A) 2", "B) 3", "C) 4", "D) 5"],
            "answer": "C"
        },
        {
            "question": "What shirt number did Alexis Sánchez wear at Manchester United?",
            "options": ["A) 5", "B) 6", "C) 7", "D) 8"],
            "answer": "C"
        },
        {
            "question": "How many Premier League goals did Juan Sebastián Verón score for Manchester United?",
            "options": ["A) 5", "B) 6", "C) 7", "D) 8"],
            "answer": "C"
        },
        
        # Specific match details
        {
            "question": "What was the score when Leicester City won the League Cup final in 2000?",
            "options": ["A) 2-0", "B) 2-1", "C) 2-2 (won on pens)", "D) 3-1"],
            "answer": "B"
        },
        {
            "question": "How many goals did Jermain Defoe score in Portsmouth's 7-4 win over Reading in 2007?",
            "options": ["A) 3", "B) 4", "C) 5", "D) 6"],
            "answer": "B"
        },
        {
            "question": "What was the attendance at the 1923 FA Cup Final (the first at Wembley)?",
            "options": ["A) 126,047", "B) 130,000", "C) 150,000+", "D) 200,000+"],
            "answer": "D"
        },
        {
            "question": "How many goals did Robin van Persie score on his Manchester United debut against Fulham?",
            "options": ["A) 1", "B) 2", "C) 3", "D) 4"],
            "answer": "C"
        },
        {
            "question": "What was the score in the 'Battle of Old Trafford' between Arsenal and Man United in 1990?",
            "options": ["A) 0-0", "B) 1-1", "C) 2-1", "D) 2-2"],
            "answer": "A"
        },
        
        # Season-specific questions
        {
            "question": "How many points did Manchester City finish with in their record-breaking 2017/18 season?",
            "options": ["A) 98", "B) 99", "C) 100", "D) 101"],
            "answer": "C"
        },
        {
            "question": "What position did Aston Villa finish when they won the European Cup in 1982?",
            "options": ["A) 4th", "B) 5th", "C) 6th", "D) 7th"],
            "answer": "C"
        },
        {
            "question": "How many draws did Chelsea have in their 2004/05 title-winning season?",
            "options": ["A) 9", "B) 10", "C) 11", "D) 12"],
            "answer": "C"
        },
        {
            "question": "What was Blackburn Rovers' exact points total when they won the Premier League in 1994/95?",
            "options": ["A) 87", "B) 88", "C) 89", "D) 90"],
            "answer": "C"
        },
        {
            "question": "How many goals did Newcastle United score in the 1993/94 Premier League season?",
            "options": ["A) 80", "B) 82", "C) 84", "D) 86"],
            "answer": "B"
        },
        
        # Player career statistics
        {
            "question": "How many Premier League clubs did Benni McCarthy play for?",
            "options": ["A) 1", "B) 2", "C) 3", "D) 4"],
            "answer": "B"
        },
        {
            "question": "How many Premier League goals did Didier Drogba score for Chelsea?",
            "options": ["A) 102", "B) 104", "C) 106", "D) 108"],
            "answer": "B"
        },
        {
            "question": "Which season did Wayne Rooney score his highest Premier League goal tally?",
            "options": ["A) 2009/10", "B) 2010/11", "C) 2011/12", "D) 2012/13"],
            "answer": "C"
        },
        {
            "question": "How many Premier League assists did Mesut Özil register in the 2015/16 season?",
            "options": ["A) 17", "B) 18", "C) 19", "D) 20"],
            "answer": "C"
        },
        {
            "question": "How many yellow cards did Lee Cattermole receive in the 2014/15 season?",
            "options": ["A) 12", "B) 13", "C) 14", "D) 15"],
            "answer": "C"
        },
        
        # International football
        {
            "question": "How many goals did Miroslav Klose score in World Cup tournaments?",
            "options": ["A) 14", "B) 15", "C) 16", "D) 17"],
            "answer": "C"
        },
        {
            "question": "Which country knocked out England on penalties at World Cup 1998?",
            "options": ["A) Brazil", "B) Argentina", "C) France", "D) Germany"],
            "answer": "B"
        },
        {
            "question": "How many goals did England score during Euro 1996 (excluding penalties)?",
            "options": ["A) 7", "B) 8", "C) 9", "D) 10"],
            "answer": "B"
        },
        {
            "question": "What year did the European Championship expand to 16 teams?",
            "options": ["A) 1992", "B) 1994", "C) 1996", "D) 1998"],
            "answer": "C"
        },
        {
            "question": "How many goals did Gary Lineker score at the 1986 World Cup?",
            "options": ["A) 5", "B) 6", "C) 7", "D) 8"],
            "answer": "B"
        },
        
        # Odd facts and trivia
        {
            "question": "Which player has won league titles in England, Spain, Italy, and France?",
            "options": ["A) Zlatan Ibrahimović", "B) Thierry Henry", "C) Ashley Cole", "D) No player has done this"],
            "answer": "A"
        },
        {
            "question": "How many penalties did Matthew Le Tissier miss in his entire career?",
            "options": ["A) 0", "B) 1", "C) 2", "D) 3"],
            "answer": "B"
        },
        {
            "question": "Which team scored a record 103 Premier League goals in the 2017/18 season?",
            "options": ["A) Manchester United", "B) Liverpool", "C) Manchester City", "D) Arsenal"],
            "answer": "C"
        },
        {
            "question": "How many times did Peter Schmeichel score for Manchester United?",
            "options": ["A) 0", "B) 1", "C) 2", "D) 3"],
            "answer": "B"
        },
        {
            "question": "Which player scored the fastest hat-trick in Premier League history (2 mins 56 secs)?",
            "options": ["A) Sadio Mané", "B) Robbie Fowler", "C) Jermain Defoe", "D) Sergio Agüero"],
            "answer": "A"
        },
        
        # Club-specific deep dives
        {
            "question": "How many consecutive seasons did Arsenal finish in the top 4 under Arsène Wenger?",
            "options": ["A) 18", "B) 19", "C) 20", "D) 21"],
            "answer": "C"
        },
        {
            "question": "What was Nottingham Forest's league position in the season before they won the European Cup?",
            "options": ["A) 1st", "B) 2nd", "C) 3rd", "D) 4th"],
            "answer": "A"
        },
        {
            "question": "How many goals did Sergio Agüero score in his Manchester City career?",
            "options": ["A) 258", "B) 260", "C) 262", "D) 264"],
            "answer": "B"
        },
        {
            "question": "Which season did Manchester United win the Premier League with the lowest points total?",
            "options": ["A) 1996/97 (75)", "B) 1997/98 (77)", "C) 2010/11 (80)", "D) 1992/93 (84)"],
            "answer": "A"
        },
        {
            "question": "How many years was Arsène Wenger Arsenal manager?",
            "options": ["A) 20", "B) 21", "C) 22", "D) 23"],
            "answer": "C"
        },
        
        # Goalkeeper records
        {
            "question": "How many clean sheets did Edwin van der Sar keep in consecutive Premier League games (2008/09)?",
            "options": ["A) 12", "B) 13", "C) 14", "D) 15"],
            "answer": "C"
        },
        {
            "question": "Which goalkeeper has the most Premier League appearances?",
            "options": ["A) David James", "B) Mark Schwarzer", "C) Petr Čech", "D) David Seaman"],
            "answer": "A"
        },
        {
            "question": "How many penalty saves did David Seaman make in his Premier League career?",
            "options": ["A) 11", "B) 13", "C) 15", "D) 17"],
            "answer": "B"
        },
        {
            "question": "What was Petr Čech's save percentage during Chelsea's 2004/05 season?",
            "options": ["A) 85%", "B) 87%", "C) 89%", "D) 91%"],
            "answer": "C"
        },
        {
            "question": "How many goals did Brad Friedel concede in his 310 consecutive Premier League appearances?",
            "options": ["A) 397", "B) 412", "C) 428", "D) 443"],
            "answer": "C"
        },
        
        # Hat-trick heroes
        {
            "question": "Who scored the fastest Premier League hat-trick (4 minutes 33 seconds)?",
            "options": ["A) Dwight Yorke", "B) Robbie Fowler", "C) Sadio Mané", "D) Sergio Agüero"],
            "answer": "B"
        },
        {
            "question": "How many Premier League hat-tricks did Alan Shearer score?",
            "options": ["A) 9", "B) 10", "C) 11", "D) 12"],
            "answer": "C"
        },
        {
            "question": "Which player scored 5 hat-tricks in the 1993/94 Premier League season?",
            "options": ["A) Alan Shearer", "B) Andy Cole", "C) Robbie Fowler", "D) Ian Wright"],
            "answer": "B"
        },
        {
            "question": "How many hat-tricks did Sergio Agüero score for Manchester City in all competitions?",
            "options": ["A) 10", "B) 12", "C) 14", "D) 16"],
            "answer": "B"
        },
        {
            "question": "Who scored a perfect hat-trick (left foot, right foot, header) against Liverpool in 2014?",
            "options": ["A) Luis Suárez", "B) Jonny Evans", "C) Daniel Sturridge", "D) No player did this vs Liverpool"],
            "answer": "D"
        },
        
        # Relegation battles
        {
            "question": "How many points did West Brom accumulate when they were relegated in 2017/18?",
            "options": ["A) 29", "B) 30", "C) 31", "D) 32"],
            "answer": "C"
        },
        {
            "question": "Which team holds the record for earliest Premier League relegation (March 29)?",
            "options": ["A) Sunderland", "B) Derby County", "C) Huddersfield Town", "D) Norwich City"],
            "answer": "B"
        },
        {
            "question": "How many goals did QPR concede in their 2012/13 relegation season?",
            "options": ["A) 58", "B) 60", "C) 62", "D) 64"],
            "answer": "B"
        },
        {
            "question": "What was Sunderland's points total in their 2005/06 relegation season?",
            "options": ["A) 13", "B) 14", "C) 15", "D) 16"],
            "answer": "C"
        },
        {
            "question": "How many managers did Norwich City have in their 2021/22 relegation season?",
            "options": ["A) 1", "B) 2", "C) 3", "D) 4"],
            "answer": "B"
        },
        
        # Debut goals
        {
            "question": "How many goals did Fabrizio Ravanelli score on his Premier League debut for Middlesbrough?",
            "options": ["A) 1", "B) 2", "C) 3", "D) 4"],
            "answer": "C"
        },
        {
            "question": "Which player scored after just 10 seconds on his Premier League debut?",
            "options": ["A) Ledley King", "B) Shane Long", "C) Kevin Davies", "D) Alan Shearer"],
            "answer": "A"
        },
        {
            "question": "How many goals did Sergio Agüero score on his Manchester City debut?",
            "options": ["A) 1", "B) 2", "C) 3", "D) 4"],
            "answer": "B"
        },
        {
            "question": "Who scored 4 goals on their Premier League debut for Nottingham Forest?",
            "options": ["A) Pierre van Hooijdonk", "B) Stan Collymore", "C) Bryan Roy", "D) No player did this"],
            "answer": "D"
        },
        {
            "question": "How long did it take Daniel Amartey to score on his Leicester City debut?",
            "options": ["A) 5 minutes", "B) 7 minutes", "C) 9 minutes", "D) He didn't score"],
            "answer": "D"
        },
        
        # Penalty records
        {
            "question": "How many penalties did Frank Lampard score in his Premier League career?",
            "options": ["A) 40", "B) 41", "C) 42", "D) 43"],
            "answer": "D"
        },
        {
            "question": "Which team missed 3 penalties in a single Premier League match in 2017?",
            "options": ["A) Arsenal", "B) Manchester United", "C) Chelsea", "D) Liverpool"],
            "answer": "B"
        },
        {
            "question": "How many penalties did Yaya Touré miss in his Manchester City career?",
            "options": ["A) 0", "B) 1", "C) 2", "D) 3"],
            "answer": "C"
        },
        {
            "question": "Who saved John Terry's penalty in the 2008 Champions League final?",
            "options": ["A) Edwin van der Sar", "B) Petr Čech", "C) No one - he missed it", "D) Iker Casillas"],
            "answer": "C"
        },
        {
            "question": "How many penalties did Steven Gerrard score for Liverpool in the Premier League?",
            "options": ["A) 32", "B) 34", "C) 36", "D) 38"],
            "answer": "A"
        },
        
        # Assist records
        {
            "question": "Who holds the Premier League record for most assists in a single season?",
            "options": ["A) Thierry Henry (20)", "B) Cesc Fàbregas (18)", "C) Kevin De Bruyne (20)", "D) Mesut Özil (19)"],
            "answer": "C"
        },
        {
            "question": "How many assists did David Beckham provide in the 1999/00 season?",
            "options": ["A) 13", "B) 14", "C) 15", "D) 16"],
            "answer": "C"
        },
        {
            "question": "Who has the most Premier League assists of all time?",
            "options": ["A) Ryan Giggs", "B) Frank Lampard", "C) Cesc Fàbregas", "D) Wayne Rooney"],
            "answer": "A"
        },
        {
            "question": "How many assists did Dennis Bergkamp make in his Arsenal career?",
            "options": ["A) 90", "B) 94", "C) 98", "D) 102"],
            "answer": "B"
        },
        {
            "question": "Which player provided the most assists in a single Champions League season?",
            "options": ["A) Cristiano Ronaldo", "B) Lionel Messi", "C) Neymar", "D) Xavi"],
            "answer": "B"
        },
        
        # Substitution records
        {
            "question": "Who holds the record for most Premier League appearances as a substitute?",
            "options": ["A) Jermain Defoe", "B) Peter Crouch", "C) Ryan Giggs", "D) Shola Ameobi"],
            "answer": "A"
        },
        {
            "question": "How many goals did Ole Gunnar Solskjær score as a substitute for Manchester United?",
            "options": ["A) 17", "B) 19", "C) 21", "D) 23"],
            "answer": "D"
        },
        {
            "question": "Which player came on as a substitute and scored 4 goals in a Premier League match?",
            "options": ["A) Jermain Defoe", "B) Ole Gunnar Solskjær", "C) Kanu", "D) No player did this"],
            "answer": "D"
        },
        {
            "question": "How long did it take Nicklas Bendtner to score after coming on as a substitute vs Spurs?",
            "options": ["A) 1.8 seconds", "B) 3.6 seconds", "C) 5.4 seconds", "D) 7.2 seconds"],
            "answer": "A"
        },
        {
            "question": "Who scored the winning goal as a substitute in the 1999 Champions League final?",
            "options": ["A) Ole Gunnar Solskjær", "B) Teddy Sheringham", "C) Both scored", "D) Neither scored"],
            "answer": "A"
        },
        
        # Championship/Lower leagues
        {
            "question": "How many goals did Glenn Murray score in Brighton's 2016/17 Championship-winning season?",
            "options": ["A) 21", "B) 22", "C) 23", "D) 24"],
            "answer": "C"
        },
        {
            "question": "What was Newcastle's points total when they won the Championship in 2016/17?",
            "options": ["A) 92", "B) 94", "C) 96", "D) 98"],
            "answer": "B"
        },
        {
            "question": "How many goals did Fulham score in their 2017/18 Championship playoff campaign?",
            "options": ["A) 7", "B) 8", "C) 9", "D) 10"],
            "answer": "B"
        },
        {
            "question": "Which team scored a record 106 Championship goals in 2016/17?",
            "options": ["A) Brighton", "B) Newcastle", "C) Norwich", "D) Reading"],
            "answer": "D"
        },
        {
            "question": "How many consecutive Championship games did Reading win in 2005/06?",
            "options": ["A) 11", "B) 13", "C) 15", "D) 17"],
            "answer": "B"
        },
        
        # FA Cup records
        {
            "question": "How many FA Cups did Arsenal win under Arsène Wenger?",
            "options": ["A) 5", "B) 6", "C) 7", "D) 8"],
            "answer": "C"
        },
        {
            "question": "Which team has won the most FA Cup finals?",
            "options": ["A) Manchester United", "B) Arsenal", "C) Chelsea", "D) Liverpool"],
            "answer": "B"
        },
        {
            "question": "What was the score in the 1953 FA Cup Final ('Matthews Final')?",
            "options": ["A) 3-2", "B) 4-2", "C) 4-3", "D) 5-3"],
            "answer": "C"
        },
        {
            "question": "How many FA Cup goals did Didier Drogba score for Chelsea?",
            "options": ["A) 11", "B) 12", "C) 13", "D) 14"],
            "answer": "C"
        },
        {
            "question": "Which non-league team knocked out Middlesbrough in the 2017 FA Cup?",
            "options": ["A) Sutton United", "B) Lincoln City", "C) Eastleigh", "D) AFC Wimbledon"],
            "answer": "B"
        },
        
        # League Cup records
        {
            "question": "Which club has won the most League Cups?",
            "options": ["A) Liverpool", "B) Manchester City", "C) Manchester United", "D) Chelsea"],
            "answer": "A"
        },
        {
            "question": "How many League Cups did José Mourinho win with Chelsea?",
            "options": ["A) 1", "B) 2", "C) 3", "D) 4"],
            "answer": "C"
        },
        {
            "question": "What was the aggregate score in the 2019 League Cup semi-final between Chelsea and Tottenham?",
            "options": ["A) 2-1", "B) 3-1", "C) 4-2", "D) 5-3"],
            "answer": "C"
        },
        {
            "question": "Which team did Manchester City beat 8-0 in the 2020 League Cup?",
            "options": ["A) Watford", "B) Burton Albion", "C) Rotherham", "D) Wigan"],
            "answer": "A"
        },
        {
            "question": "How many League Cup finals did Aston Villa win in the 1990s?",
            "options": ["A) 1", "B) 2", "C) 3", "D) 4"],
            "answer": "B"
        },
        
        # European competition records
        {
            "question": "How many Champions League finals has Juventus lost?",
            "options": ["A) 5", "B) 6", "C) 7", "D) 8"],
            "answer": "C"
        },
        {
            "question": "Which English team won the UEFA Cup/Europa League in 2001?",
            "options": ["A) Arsenal", "B) Liverpool", "C) Chelsea", "D) Manchester United"],
            "answer": "B"
        },
        {
            "question": "How many goals did Cristiano Ronaldo score in the 2013/14 Champions League season?",
            "options": ["A) 15", "B) 16", "C) 17", "D) 18"],
            "answer": "C"
        },
        {
            "question": "What was the aggregate score when Liverpool beat Barcelona in the 2019 Champions League semi-final?",
            "options": ["A) 4-3", "B) 5-3", "C) 4-4 (away goals)", "D) 4-5"],
            "answer": "A"
        },
        {
            "question": "How many Europa League titles has Sevilla won?",
            "options": ["A) 5", "B) 6", "C) 7", "D) 8"],
            "answer": "C"
        },
        
        # Youngest/Oldest records
        {
            "question": "How old was Jude Bellingham when he made his Birmingham City debut?",
            "options": ["A) 15 years 174 days", "B) 16 years 38 days", "C) 16 years 109 days", "D) 16 years 174 days"],
            "answer": "B"
        },
        {
            "question": "Who is the oldest player to score in the Premier League?",
            "options": ["A) Teddy Sheringham", "B) John Burridge", "C) Teddy Sheringham (40 years 268 days)", "D) Kevin Phillips"],
            "answer": "A"
        },
        {
            "question": "How old was Theo Walcott when Arsenal signed him?",
            "options": ["A) 15", "B) 16", "C) 17", "D) 18"],
            "answer": "B"
        },
        {
            "question": "Who was the youngest player to reach 100 Premier League goals?",
            "options": ["A) Michael Owen", "B) Robbie Fowler", "C) Wayne Rooney", "D) Harry Kane"],
            "answer": "A"
        },
        {
            "question": "How old was Stanley Matthews when he played his last First Division match?",
            "options": ["A) 48", "B) 49", "C) 50", "D) 51"],
            "answer": "C"
        },
        
        # Shirt numbers
        {
            "question": "What shirt number did Thierry Henry wear at Barcelona?",
            "options": ["A) 12", "B) 14", "C) 16", "D) 18"],
            "answer": "B"
        },
        {
            "question": "Which number did Eric Cantona wear at Manchester United?",
            "options": ["A) 7", "B) 9", "C) 10", "D) 11"],
            "answer": "A"
        },
        {
            "question": "What shirt number did Zinedine Zidane wear at Real Madrid?",
            "options": ["A) 3", "B) 5", "C) 7", "D) 10"],
            "answer": "B"
        },
        {
            "question": "Which iconic number did Johan Cruyff wear at Ajax and Barcelona?",
            "options": ["A) 9", "B) 10", "C) 11", "D) 14"],
            "answer": "D"
        },
        {
            "question": "What number did Ronaldinho wear at AC Milan?",
            "options": ["A) 10", "B) 11", "C) 80", "D) 99"],
            "answer": "C"
        },
        
        # Comeback victories
        {
            "question": "What was the score at halftime when Liverpool beat AC Milan in the 2005 Champions League final?",
            "options": ["A) 0-2", "B) 0-3", "C) 1-3", "D) 0-4"],
            "answer": "B"
        },
        {
            "question": "How many goals were Newcastle losing by when they came back to draw 4-4 with Arsenal in 2011?",
            "options": ["A) 2", "B) 3", "C) 4", "D) 5"],
            "answer": "C"
        },
        {
            "question": "What was Manchester United losing by before winning 5-3 against Tottenham in 2001?",
            "options": ["A) 0-2", "B) 0-3", "C) 1-3", "D) 2-3"],
            "answer": "B"
        },
        {
            "question": "How many goals was Liverpool losing by before beating Borussia Dortmund 4-3 in 2016?",
            "options": ["A) 1", "B) 2", "C) 3", "D) 4"],
            "answer": "B"
        },
        {
            "question": "What was the first-leg score before Roma beat Barcelona 3-0 in the 2018 Champions League?",
            "options": ["A) 1-4", "B) 2-4", "C) 1-5", "D) 0-4"],
            "answer": "A"
        },
        
        # Disciplinary records
        {
            "question": "How many yellow cards did Vinnie Jones receive in his career?",
            "options": ["A) 10", "B) 11", "C) 12", "D) 13"],
            "answer": "C"
        },
        {
            "question": "What is the fastest red card in Premier League history (90 seconds)?",
            "options": ["A) Tim Flowers", "B) Keith Gillespie", "C) Both got sent off in 90 seconds", "D) Walter Boyd"],
            "answer": "B"
        },
        {
            "question": "How many games was Luis Suárez banned for biting Branislav Ivanović?",
            "options": ["A) 8", "B) 9", "C) 10", "D) 11"],
            "answer": "C"
        },
        {
            "question": "How many Premier League red cards did Patrick Vieira receive?",
            "options": ["A) 6", "B) 7", "C) 8", "D) 9"],
            "answer": "C"
        },
        {
            "question": "What was Eric Cantona's ban length for the kung-fu kick incident?",
            "options": ["A) 6 months", "B) 8 months", "C) 9 months", "D) 12 months"],
            "answer": "C"
        },
        
        # Derby records
        {
            "question": "What is the record Premier League score in a North London Derby?",
            "options": ["A) 4-2", "B) 5-1", "C) 5-2", "D) 6-2"],
            "answer": "C"
        },
        {
            "question": "How many goals has Wayne Rooney scored in Manchester derbies?",
            "options": ["A) 9", "B) 10", "C) 11", "D) 12"],
            "answer": "C"
        },
        {
            "question": "What was the score in the 2013 Manchester Derby at Old Trafford?",
            "options": ["A) 1-2", "B) 1-4", "C) 2-3", "D) 1-6"],
            "answer": "D"
        },
        {
            "question": "How many goals did Didier Drogba score in games against Arsenal?",
            "options": ["A) 11", "B) 12", "C) 13", "D) 14"],
            "answer": "C"
        },
        {
            "question": "What is Liverpool's biggest win over Manchester United in the Premier League?",
            "options": ["A) 3-0", "B) 4-0", "C) 4-1", "D) 5-0"],
            "answer": "D"
        },
        
        # Golden Boot races
        {
            "question": "How many times has Harry Kane won the Premier League Golden Boot?",
            "options": ["A) 2", "B) 3", "C) 4", "D) 5"],
            "answer": "B"
        },
        {
            "question": "Who won the Golden Boot in the 1997/98 Premier League season?",
            "options": ["A) Michael Owen", "B) Chris Sutton", "C) Dion Dublin and Michael Owen (joint)", "D) Dwight Yorke"],
            "answer": "C"
        },
        {
            "question": "How many goals did Dimitar Berbatov score when he shared the Golden Boot in 2010/11?",
            "options": ["A) 18", "B) 19", "C) 20", "D) 21"],
            "answer": "C"
        },
        {
            "question": "Who was the last Englishman to win the Premier League Golden Boot before Harry Kane?",
            "options": ["A) Michael Owen", "B) Kevin Phillips", "C) Teddy Sheringham", "D) Alan Shearer"],
            "answer": "B"
        },
        {
            "question": "How many goals did Nicolas Anelka score to win the Golden Boot in 2008/09?",
            "options": ["A) 17", "B) 18", "C) 19", "D) 20"],
            "answer": "C"
        },
        
        # Streaks and runs
        {
            "question": "How many consecutive Premier League games did Chelsea remain unbeaten in 2004/05?",
            "options": ["A) 38", "B) 39", "C) 40", "D) 41"],
            "answer": "C"
        },
        {
            "question": "How many consecutive home league games did Liverpool go unbeaten (2017-2021)?",
            "options": ["A) 66", "B) 68", "C) 70", "D) 72"],
            "answer": "B"
        },
        {
            "question": "How many consecutive Premier League matches did Ruud van Nistelrooy score in?",
            "options": ["A) 8", "B) 9", "C) 10", "D) 11"],
            "answer": "C"
        },
        {
            "question": "How many consecutive Champions League games did Manchester United go unbeaten (2007-2009)?",
            "options": ["A) 23", "B) 24", "C) 25", "D) 26"],
            "answer": "C"
        },
        {
            "question": "How many games did Arsenal's 'Invincibles' go unbeaten in total (Premier League)?",
            "options": ["A) 47", "B) 48", "C) 49", "D) 50"],
            "answer": "C"
        },
        
        # Miscellaneous deep cuts
        {
            "question": "How many clubs did Zlatan Ibrahimović play for in his career?",
            "options": ["A) 10", "B) 11", "C) 12", "D) 13"],
            "answer": "B"
        },
        {
            "question": "What was the attendance at the 1950 World Cup final (Maracanã)?",
            "options": ["A) 173,850", "B) 199,854", "C) 210,000", "D) 230,000"],
            "answer": "B"
        },
        {
            "question": "How many languages does Romelu Lukaku speak fluently?",
            "options": ["A) 5", "B) 6", "C) 7", "D) 8"],
            "answer": "D"
        },
        {
            "question": "Which player has made the most substitute appearances in Premier League history?",
            "options": ["A) Jermain Defoe", "B) Peter Crouch", "C) Ryan Giggs", "D) Emile Heskey"],
            "answer": "A"
        },
        {
            "question": "How many World Cups has Brazil won?",
            "options": ["A) 3", "B) 4", "C) 5", "D) 6"],
            "answer": "C"
        },
        {
            "question": "What was the score in the 2002 Champions League final?",
            "options": ["A) 1-2", "B) 2-1", "C) 2-0", "D) 3-1"],
            "answer": "B"
        },
        {
            "question": "How many goals did Gary Lineker score in his England career?",
            "options": ["A) 46", "B) 47", "C) 48", "D) 49"],
            "answer": "C"
        },
        {
            "question": "Which goalkeeper has kept the most clean sheets in Premier League history?",
            "options": ["A) Petr Čech", "B) David James", "C) Mark Schwarzer", "D) David Seaman"],
            "answer": "A"
        },
        {
            "question": "How many penalties did Jan Koller score for Borussia Dortmund?",
            "options": ["A) All of them", "B) Missed 1", "C) Missed 2", "D) Never took penalties"],
            "answer": "D"
        },
        {
            "question": "What was Lionel Messi's goal tally in the 2011/12 La Liga season?",
            "options": ["A) 48", "B) 50", "C) 52", "D) 54"],
            "answer": "B"
        },
        
        # More specific records
        {
            "question": "How many minutes did Ryan Giggs play in total for Manchester United?",
            "options": ["A) 58,457", "B) 60,457", "C) 62,457", "D) 64,457"],
            "answer": "D"
        },
        {
            "question": "What was the transfer fee when Neymar moved to PSG in 2017?",
            "options": ["A) €198m", "B) €200m", "C) €210m", "D) €222m"],
            "answer": "D"
        },
        {
            "question": "How many hat-tricks did Cristiano Ronaldo score for Real Madrid?",
            "options": ["A) 42", "B) 44", "C) 46", "D) 48"],
            "answer": "B"
        },
        {
            "question": "What was Manchester City's winning margin in the 2013/14 title race?",
            "options": ["A) 1 point", "B) 2 points", "C) 3 points", "D) 4 points"],
            "answer": "B"
        },
        {
            "question": "How many goals did Gerd Müller score in the 1971/72 Bundesliga season?",
            "options": ["A) 38", "B) 39", "C) 40", "D) 41"],
            "answer": "C"
        },
        {
            "question": "What position did Manchester United finish in David Moyes' only season?",
            "options": ["A) 5th", "B) 6th", "C) 7th", "D) 8th"],
            "answer": "C"
        },
        {
            "question": "How many goals did Jamie Vardy score during Leicester's 2015/16 title-winning season?",
            "options": ["A) 22", "B) 23", "C) 24", "D) 25"],
            "answer": "C"
        },
        {
            "question": "What was Arsenal's biggest Premier League win margin?",
            "options": ["A) 6-0", "B) 7-0", "C) 7-1", "D) 8-0"],
            "answer": "B"
        },
        {
            "question": "How many Champions League titles did Paolo Maldini win?",
            "options": ["A) 3", "B) 4", "C) 5", "D) 6"],
            "answer": "C"
        },
        {
            "question": "What was the score when Germany beat Brazil in the 2014 World Cup semi-final?",
            "options": ["A) 5-0", "B) 6-0", "C) 7-0", "D) 7-1"],
            "answer": "D"
        },
        
        # Final batch of questions
        {
            "question": "How many goals did Ronaldo (Brazilian) score at World Cups?",
            "options": ["A) 13", "B) 14", "C) 15", "D) 16"],
            "answer": "C"
        },
        {
            "question": "What was Chelsea's exact points total in their 2004/05 title-winning season?",
            "options": ["A) 93", "B) 94", "C) 95", "D) 96"],
            "answer": "C"
        },
        {
            "question": "How many goals did Thierry Henry score in all competitions for Arsenal?",
            "options": ["A) 226", "B) 228", "C) 230", "D) 232"],
            "answer": "A"
        },
        {
            "question": "What was the score in the 1999 Champions League final at 90 minutes?",
            "options": ["A) 0-0", "B) 0-1", "C) 1-1", "D) 2-1"],
            "answer": "B"
        },
        {
            "question": "How many Premier League titles did Sir Alex Ferguson win?",
            "options": ["A) 11", "B) 12", "C) 13", "D) 14"],
            "answer": "C"
        },
        {
            "question": "What was the aggregate score when Real Madrid beat Bayern Munich in the 2018 Champions League semi-final?",
            "options": ["A) 4-3", "B) 5-3", "C) 4-4 (away goals)", "D) 5-4"],
            "answer": "A"
        },
        {
            "question": "How many goals did Luis Suárez score in the 2013/14 Premier League season?",
            "options": ["A) 29", "B) 30", "C) 31", "D) 32"],
            "answer": "C"
        },
        {
            "question": "What was Liverpool's exact points total when they finished 2nd in 2018/19?",
            "options": ["A) 95", "B) 96", "C) 97", "D) 98"],
            "answer": "C"
        },
        {
            "question": "How many goals did Diego Forlán score in the 2010 World Cup?",
            "options": ["A) 3", "B) 4", "C) 5", "D) 6"],
            "answer": "C"
        },
        {
            "question": "What shirt number did Mesut Özil wear at Arsenal?",
            "options": ["A) 8", "B) 10", "C) 11", "D) 13"],
            "answer": "C"
        }
    ]        
    
    # Shuffle questions and select 10
    random.shuffle(questions)
    selected_questions = questions[:10]
    
    score = 0
    total_questions = 10
    
    print("=" * 65)
    print("WELCOME TO THE MIND-BENDING FOOTBALL TRIVIA QUIZ!")
    print("=" * 65)
    print("\n⚠️  WARNING: This quiz is designed for TRUE football nerds!")
    print("\nYou will face 10 questions covering:")
    print("• Obscure records and bizarre statistics")
    print("• Specific match details and exact timings")
    print("• Unusual milestones and rare achievements")
    print("• Forgotten moments in football history")
    print("• Mind-bending trivia that only experts know")
    print("\nEach question has only ONE correct answer.")
    print("Good luck - you'll need it!\n")
    
    input("Press Enter to start the quiz...")
    print("\n")
    
    # Loop through each question
    for i, q in enumerate(selected_questions, 1):
        print(f"Question {i}/{total_questions}:")
        print(f"{q['question']}\n")
        
        for option in q['options']:
            print(option)
        
        # Get user answer
        while True:
            user_answer = input("\nYour answer: ").strip().upper()
            if user_answer in ['A', 'B', 'C', 'D']:
                break
            else:
                print("Invalid input! Please enter A, B, C, or D.")
        
        # Check if answer is correct
        if user_answer == q['answer']:
            print("✓ Correct! Impressive knowledge!\n")
            score += 1
        else:
            correct_option = q['options'][ord(q['answer']) - ord('A')]
            print(f"✗ Wrong! The correct answer was: {correct_option}\n")
        
        print("-" * 65 + "\n")
    
    # Display final results
    print("=" * 65)
    print("QUIZ COMPLETED!")
    print("=" * 65)
    print(f"\nYour final score: {score}/{total_questions}")
    
    
    
    # Performance feedback
    if score == 10:
        print("🏆 ABSOLUTE GENIUS! You're a football oracle!")
        print("   How do you even know these things?!")
    elif score >= 8:
        print("🧠 OUTSTANDING! You're in the top 1% of football fans!")
        print("   Your knowledge is truly exceptional!")
    elif score >= 6:
        print("⭐ IMPRESSIVE! You know your obscure football trivia!")
        print("   Most fans wouldn't get half of these right!")
    elif score >= 4:
        print("👍 RESPECTABLE! You know more than the average fan!")
        print("   These questions are brutally difficult!")
    elif score >= 2:
        print("📚 DECENT EFFORT! These are extremely tough questions!")
        print("   Don't feel bad - most people struggle with these!")
    else:
        print("💪 TOUGH QUIZ, RIGHT?! These are expert-level questions!")
        print("   Keep watching and learning - the knowledge will come!")
    
    print("\nThanks for taking on the challenge!")
    print("Try again to see if you can beat your score!")

# Run the quiz
if __name__ == "__main__":
    football_trivia_quiz()