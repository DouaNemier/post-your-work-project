import time
import pandas as pd
import numpy as np

CITY_DATA = { 
    'chicago': 'chicago.csv',
    'new york city': 'new_york_city.csv',
    'washington': 'washington.csv' 
    }


def get_filters():
    """
    Asks user to specify a city, month, and day to analyze.
    """


    print('Hello! Let\'s explore some US bikeshare data!')


    # CITY
    while True:
        city = input("Choose a city (Chicago, New York City, Washington): ").lower() 
        if city in CITY_DATA:

            break

        else:

            print("invalid city. Try again.")

    # MONTH
    months = ['january','february','march','april','may','june','all']
    while True:
        month = input("Choose a month (january to june) or 'all': ").lower()
        if month in months:
            break

        else:

            print("Invalid month. Try again.")

    # DAY 
    days = ['monday','tuesday','wednesday','thursday','friday',
    'saturday','sunday','all']

    while True:

        day = input("Choose a day of the week or 'all': ").lower()
        if day in days:

            break

        else:

            print("invalid day. Try again.")  

    print('-' * 40)
    return city, month, day


def load_data(city, month, day):
    """Loads and filters data."""


    df = pd.read_csv(CITY_DATA[city])


    # Convert time column
    df['Start Time'] = pd.to_datetime(df['Start Time'])  


    # Extract 
    df['month'] = df['Start Time'].dt.month
    df['day_of_week'] = df['Start Time'].dt.day_name().str.lower()
    df['hour'] = df['Start Time'].dt.hour

    # Filter month
    if month != 'all':
        months = ['january','february','march','april','may','june']
        df = df[df['month'] == months.index(month) + 1] 

    # Filter day
    if day != 'all':
        df = df[df['day_of_week'] == day]
           

    return df


def time_stats(df):
    """Displays statistics on the most frequent times of travel."""
    
    print('\nCalculating The Most Frequent Times of Travel...\n')
    start_time = time.time()

    print("Most Common Month:",df['month'].mode()[0])
    print("Most Common Day of Week:",df['day_of_week'].mode()[0])
    print("Most Common Start Hour:",df['hour'].mode()[0])


    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def station_stats(df):
    """Displays statistics on the most popular stations and trip."""

    print('\nCalculating The Most Popular Stations and Trip...\n')
    start_time = time.time()

    print("Most Common Start Station:", df['Start Station'].mode()[0])
    print("Most Common End Station:", df['End Station'].mode()[0])


    df['trip'] = df['Start Station'] + "to" + df['End Station']
    print("Most Common Trip:", df['trip'].mode()[0])


    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def trip_duration_stats(df):
    """Displays statistics on the total and average trip duration."""

    print('\nCalculating Trip Duration...\n')
    start_time = time.time()

    print("Total Travel Time:",df['Trip Duration'].sum())
    print("Average Travel Time:",df['Trip Duration'].mean())


    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def user_stats(df):
    """Displays statistics on bikeshare users."""

    print('\nCalculating User Stats...\n')
    start_time = time.time()

    print("User Types:\n", df['User Type'].value_counts())

    if 'Gender' in  df.columns:

        print("\nGender Count:\n", df['Gender'].value_counts())

    else:

        print("\nGender data not available for this city.")
    
    if 'Birth Year' in df.columns:
        print("\nEarliest Birth Year:", int(df['Birth Year'].min()))
        print("Most Recent Birth Year:", int(df['Birth Year'].max()))
        print("Most Common Birth Year:", int(df['Birth Year'].mode()[0]))
    else:
        print("\nBirth year data not available for this city.")


    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def main():
    while True:
        city, month, day = get_filters()
        df = load_data(city, month, day)

        time_stats(df)
        station_stats(df)
        trip_duration_stats(df)
        user_stats(df)

        restart = input('\nWould you like to restart? Enter yes or no.\n')
        if restart.lower() != 'yes':
            break


if __name__ == "__main__":
	main()
