
import React from 'react';

import { NavigationContainer } from '@react-navigation/native';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';

import AppProvider from './src/context/AppContext';

import HomeTab from './src/screens/HomeTab';
import ProfileTab from './src/screens/ProfileTab';

const Tab = createBottomTabNavigator();

export default function App() {
  return (
    <AppProvider>

      <NavigationContainer>

        <Tab.Navigator
          screenOptions={{
            headerShown: false,

            tabBarActiveTintColor: '#DB2777',
            tabBarInactiveTintColor: '#999',

            tabBarStyle: {
              backgroundColor: '#FFFFFF',
              height: 65,
              paddingBottom: 10,
              paddingTop: 8,
            },

            tabBarLabelStyle: {
              fontWeight: 'bold',
              fontSize: 13,
            },
          }}
        >

          <Tab.Screen
            name="Home"
            component={HomeTab}
          />

          <Tab.Screen
            name="Profile"
            component={ProfileTab}
          />

        </Tab.Navigator>

      </NavigationContainer>

    </AppProvider>
  );
}
