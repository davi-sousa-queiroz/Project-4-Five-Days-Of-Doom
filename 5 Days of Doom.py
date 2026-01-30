import time

print('WELCOME TO FIVE DAYS OF DOOM 🏝️')
name = input('What is your name?: ')
print(f'Welcome {name.title()}..')
time.sleep(1)

print('Disaster struck. Your plane crashed on a mysterious island...')
time.sleep(2)

input('\nPRESS ENTER TO START')

running = True
alive = True
health = 50
day = 1
strength_buff = False
while running and alive and day <= 5:
    print(f'\n🌅 DAY {day}')
    print(f'Health: {health}')
    time.sleep(1)

    print('\nYou crawl out of the wreckage. Your leg is broken.')
    time.sleep(2)

    print('\nWhat is your first move?')
    print('(1) Search for food')
    print('(2) Search for firewood')
    print('(3) Wait for help')

    des1 = input('Enter 1, 2, or 3: ')
    while des1 not in ['1', '2', '3']:
        des1 = input('Please enter 1, 2, or 3: ')


    if des1 == '1':
        print('You try walking but collapse from pain.')
        health -= 20
        print('Health -20')
        print(f'Health: {health}')

        if health <= 0:
            print('You succumbed to your injuries...')
            time.sleep(1.5)
            print('\nYOU DIED.')
            alive = False
            break

        print('\nWhat now?')
        print('(1) Crawl forward')
        print('(2) Give up')

        des2 = input('Enter 1 or 2: ')
        while des2 not in ['1', '2']:
            des2 = input('Enter 1 or 2: ')

        if des2 == '1':
            print('You find glowing berries.')
            print('(1) Eat them')
            print('(2) Ignore them')

            des3 = input('Enter 1 or 2: ')
            while des3 not in ['1', '2']:
                des3 = input('Enter 1 or 2: ')

            if des3 == '1':
                print('The berries heal you!')
                health += 50
                print(f'Health: {health}')
            else:
                print('You move on, still injured.')

        else:
            print('You wait… and grow weaker.')
            health -= 15
            print(f'Health: {health}')
            if health <= 0:
                print('You starved...')
                time.sleep(1.5)
                print('\nYOU DIED.')
                alive = False
                break

    elif des1 == '2':
        print('You gather wood but strain your leg.')
        health -= 10
        print(f'Health: {health}')

        if health <= 0:
            print('The pain overwhelms you...')
            time.sleep(1.5)
            print('\nYOU DIED.')
            alive = False
            break

    elif des1 == '3':
        print('You wait… but no one comes.')
        health -= 15
        print(f'Health: {health}')

        if health <= 0:
            print('You didn’t survive the wait...')
            time.sleep(1.5)
            print('\nYOU DIED.')
            alive = False
            break

    print('\nNight falls. You try to sleep...')
    time.sleep(2)

    day += 1

    print(f'\n☀️DAY {day}')
    print(f'Health: {health}')
    time.sleep(1)

    print('\nYour awoken by the sounds of wild dogs.')
    time.sleep(2)

    print('\nWhat will you do?')
    print('(1) Investigate')
    print('(2) Ignore the sounds')
    print('(3) Run')
    des1b = input('Enter 1, 2, or 3: ')
    while des1b not in ['1', '2', '3']:
        des1b = input('Enter 1, 2, or 3: ')

    if des1b == '1':
        print('\nYou found and frightened the wild dogs.')
        health +=10
        print('\nHealth + 10')
        print(f'Health: {health}')

    elif des1b == '2':
        print('\nThe wild dogs followed your scent and attacked! 😱')
        health -= 35
        print('\nHealth - 35')
        print(f'Health: {health}')

        if health <= 0:
            print('\nYou were viciously mauled by the wild dogs')
            time.sleep(1.5)
            print('YOU DIED.')
            alive = False
            break

    elif des1b == '3':
        print('\nOne of the dogs caught up to you!')
        time.sleep(1.5)
        print('You we\'re bitten.')
        health -= 15
        print('\nHealth - 15')
        print(f'Health: {health}')

        if health <= 0:
            print('\nYou didn\'t survive the dogs brutality...')
            time.sleep(1.5)
            print('YOU DIED.')
            alive = False
            break

    print('\nThe sun starts to set, and your body starts to rest.')
    time.sleep(2)

    day += 1


    print('You wake up with a dry throat.')
    time.sleep(2)
    print('You need water, where will you drink from?')
    time.sleep(2)
    print('(1) A pond with magical glowing water')
    time.sleep(1)
    print('(2) A water bottle you found in the wreckage')
    time.sleep(1)
    print('(3) A small river')
    des2b = input('Enter 1, 2, or 3: ')
    while des2b not in ['1', '2', '3']:
        des2b = input('Enter 1, 2, or 3: ')
    if des2b == '1':
        print('\nThe still water poisoned you! 😖')
        health -= 25
        print('\nHealth - 25')
        print(f'Health: {health}')
        if health <= 0:
            print('\nYou were poisoned...')
            time.sleep(1.5)
            print('YOU DIED.')
            alive = False
            break
    elif des2b == '2':
        print('\nYou feel much better.')
        health += 20
        print('\nHealth + 20')
        print(f'Health: {health}')
    elif des2b == '3':
        print('\nThe water was kind of dirty..')
        health -= 10
        print('\nHealth - 10')
        print(f'Health: {health}')
        if health <= 0:
            print('\nThat water ended you...')
            time.sleep(1.5)
            print('YOU DIED')
            alive = False
            break

    print('You survived another day.')
    time.sleep(2)
    day += 1

    print('Your feeling especially bored today, what will you do?')
    time.sleep(2)
    print('(1) Sleep')
    time.sleep(1)
    print('(2) Count to 1000')
    time.sleep(1)
    print('(3) Explore')
    time.sleep(1)
    des3b = input('Enter 1, 2, or 3: ')
    while des3b not in ['1', '2', '3']:
        des3b = input('Enter 1, 2, or 3: ')
    if des3b == '1':
        print('\nYou were attacked by a tiger while you slept.')
        health -= 75
        print('\nHealth - 75')
        print(f'Health: {health}')
        if health <= 0:
            print('\nThe tiger ended you.')
            time.sleep(1.5)
            print('YOU DIED.')
            alive = False
            break
    elif des3b == '2':
        print('\nYou counted to 1000.')
        health += 15
        print('\nHealth + 15')
        print(f'Health: {health}')
    elif des3b == '3':
        print('\nYou found a magical potion!')
        time.sleep(1.5)
        print('Will you drink it?')
        time.sleep(1)
        print('(1) No.')
        time.sleep(1)
        print('(2) Yes')
        time.sleep(1)
        des3c = input('Enter 1, or 2')
        while des3c not in ['1', '2']:
            des3c = input('Enter 1, or 2 ')
        if des3c == '1':
            print('\nYou left it alone.')
        elif des3c == '2':
            print('\nYou feel stronger.')
            health += 25

            print('\nHealth + 25')
            print(f'Health: {health}')
            time.sleep(1)


    print('As day 5 approaches, you start to realize how many dangers you have overcome.')
    time.sleep(2)

    day += 1

    print('A sharp pain in your chest wakes you up..')
    time.sleep(2)
    print('(1) Run and find water immediately.')
    time.sleep(1.5)
    print('(2) Keep calm and control your breathing')
    time.sleep(1)
    ending = input('Enter 1, or 2: ')
    while ending not in ['1', '2',]:
        ending = input('Enter 1, or 2: ')
    if ending == '1':
        print('\nYou panicked, and so did your heart.')
        time.sleep(1)
        health -=1000
        print('\nHealth - 1000 💀')
        print(f'Health: {health}')
        if health <= 0:
            print('\nYou suffered a heart attack')
            time.sleep(1.5)
            print('YOU DIED')
            alive = False
            break
    elif ending == '2':
        print('\nThe pain fades away.')
        time.sleep(1)
        day += 1
        print(f'DAY {day}')
if alive and day > 5:
    print('\n🚁 A rescue helicopter spots you!')
    print(f'You survived the island, {name.title()}!')
elif not alive:
    print('\n💀 GAME OVER')























