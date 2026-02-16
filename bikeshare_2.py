import time
import pandas as pd
import numpy as np

CITY_DATA = { 'chicago': 'chicago.csv',
              'new york city': 'new_york_city.csv',
              'washington': 'washington.csv' }

def get_filters():
    """
    Asks user to specify a city, month, and day to analyze.

    Returns:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    """
    print('Hello! Let\'s explore some US bikeshare data!')

    while True:
        city = input("Choose a city you'd like to see data for: chicago, new york city, or washington: " ).strip().lower()  # get user input for city (chicago, new york city, washington). HINT: Use a while loop to handle invalid inputs

        if city in CITY_DATA:
            break
        else:
            print("That is not one of our cities in our data set, please enter again")
    # get user input for month (all, january, february, ... , june)
    months = ['all', 'january', 'february', 'march', 'april', 'may', 'june']

    while True:
        month = input("Please enter a month you'd like to view data for: ").strip().lower() # get user input for day of week (all, monday, tuesday, ... sunday)

        if month in months:
            break
        else: 
            print("That's not a valid month in our set, please enter again")


    days = ['all', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']

    while True:
        day = input("Please enter a day you'd like to view data for: ").strip().lower()

        if day in days:
            break
        else: 
            print ("That is not a valid day input, please try again")
    
    print('-'*40)
    return city, month, day


def load_data(city, month, day):
    """
    Loads data for the specified city and filters by month and day if applicable.

    Args:
        (str) city - name of the city to analyze
        (str) month - name of the month to filter by, or "all" to apply no month filter
        (str) day - name of the day of week to filter by, or "all" to apply no day filter
    Returns:
        df - Pandas DataFrame containing city data filtered by month and day
    """

    df = pd.read_csv(CITY_DATA[city])

    df['Start Time'] = pd.to_datetime(df['Start Time']) 

    df['month'] = df['Start Time'].dt.month
    df['day_of_week'] = df['Start Time'].dt.day_name()
    df['hour'] = df['Start Time'].dt.hour

    if month != 'all': 
        months = ['january', 'february', 'march', 'april', 'may', 'june']
        month_number = months.index(month) + 1 #so Jan can be [1], and so on.
        df = df[df['month'] == month_number]

    if day != 'all':
        df = df[df['day_of_week'] == day.title()]

    
    return df


def time_stats(df):
    """Displays statistics on the most frequent times of travel."""

    print('\nCalculating The Most Frequent Times of Travel...\n')
    start_time = time.time()

    if df.empty:
        print("No data available for chosen input")
        print('-'*40)
        return

    # display the most common month
    most_common_month = df['month'].value_counts().idxmax() # changed to value counts
    months_name = ['January', 'February', 'March', 'April', 'May', 'June']
    common_month_name = months_name[most_common_month - 1]
    print("Our most common month of travel is: ", common_month_name)
   
    # display the most common day of week
    most_common_day = df['day_of_week'].value_counts().idxmax()
    print("Our most common day of week chosen to travel is: ", most_common_day)
   
    # display the most common start hour
    most_common_hour = df['hour'].value_counts().idxmax()
    print("Our most common hour of travel is: ", most_common_hour)

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def station_stats(df):
    """Displays statistics on the most popular stations and trip."""

    print('\nCalculating The Most Popular Stations and Trip...\n')
    start_time = time.time()

    if df.empty:
        print("No data available")
        print('-'*40)
        return

    # display most commonly used start station
    most_common_start_station = df['Start Station'].value_counts().idxmax() 
    print("Our most common start station is: ", most_common_start_station)

    # display most commonly used end station
    most_common_end_station = df['End Station'].value_counts().idxmax()
    print("Our most common end station is: ", most_common_end_station)

    # display most frequent combination of start station and end station trip
    trip_combo = df["Start Station"] + " to " + df['End Station']
    most_common_combo = trip_combo.mode()[0]
    print("Our most common trip combo is: ", most_common_combo)

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def trip_duration_stats(df):
    """Displays statistics on the total and average trip duration."""

    print('\nCalculating Trip Duration...\n')
    start_time = time.time()

    if df.empty: 
        print("No values available")
        print('-'*40)
        return

    # display total travel time
    total_travel_time = df['Trip Duration'].sum()
    print("Our total travel time is: ", total_travel_time)
   
    # display mean travel time
    mean_travel_time = df['Trip Duration'].mean()
    print("Our mean for the trip durations is: ", mean_travel_time)

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def user_stats(df):
    """Displays statistics on bikeshare users."""

    print('\nCalculating User Stats...\n')
    start_time = time.time()

    if df.empty: 
        print("No availble data")
        print('-'*40)
        return

    # Display counts of user types
    user_types = df['User Type'].value_counts()
    print("Counts of types of users:")
    print(user_types)

    # Display counts of gender
    # but we have to account for if the column exists in the data set first
    if 'Gender' in df.columns:
        gender_counts = df['Gender'].value_counts()
        print("Counts of gender:")
        print(gender_counts)
    else: 
        print("This data is not available for this city")

    # Display earliest, most recent, and most common year of birth
    if 'Birth Year' in df.columns:
        earliest = df['Birth Year'].min()
        recent = df['Birth Year'].max()
        common_year = df['Birth Year'].mode()[0]
        print("The earliest year of birth is: ", earliest)
        print("The most recent year of birth is: ", recent)
        print("The most common year of birth is: ", common_year)
    else:
        print("This data is not available for this city")

    print("\nThis took %s seconds." % (time.time() - start_time))
    print('-'*40)


def display_raw_data(df):
    """So we can display raw data in 5 rows"""

    if df.empty:
        print("Nothing to display")
        return

    start = 0
    show_data = input('\nWould you like to see 5 lines of RAW data? Enter Yes or No.\n').strip().lower()

    while show_data == 'yes':
        end = start + 5
        print(df.iloc[start:end])

        start = end
        if start >= len(df):
            print("\nNo more data to display.")
            break
        show_data = input('\nWould you like to see 5 MORE lines of data? Enter Yes or No.\n').strip().lower()


def main():
    while True:
        city, month, day = get_filters()
        df = load_data(city, month, day)

        time_stats(df)
        station_stats(df)
        trip_duration_stats(df)
        user_stats(df)

        display_raw_data(df)

        restart = input('\nWould you like to restart? Enter yes or no.\n').strip().lower()
        if restart != 'yes':
            break


if __name__ == "__main__":
	main()
