import React from 'react';
import Layout from '@/components/Layout';
import ProtectedRoute from '@/components/ProtectedRoute';
import { useAuth } from '@/contexts/AuthContext';
import { User, Mail, Phone, Calendar, Shield } from 'lucide-react';

export default function Dashboard() {
  const { user } = useAuth();

  if (!user) return null;

  return (
    <ProtectedRoute>
      <Layout>
        <div className="px-4 py-6 sm:px-0">
          <div className="border-4 border-dashed border-gray-200 rounded-lg p-8">
            <div className="max-w-4xl mx-auto">
              <div className="text-center mb-8">
                <h1 className="text-3xl font-bold text-gray-900 mb-2">
                  Welcome to Galvan AI
                </h1>
                <p className="text-lg text-gray-600">
                  Your secure authentication dashboard
                </p>
              </div>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                {/* User Profile Card */}
                <div className="card p-6">
                  <div className="flex items-center mb-4">
                    <div className="h-12 w-12 bg-primary-100 rounded-full flex items-center justify-center">
                      <User className="h-6 w-6 text-primary-600" />
                    </div>
                    <div className="ml-4">
                      <h3 className="text-lg font-semibold text-gray-900">
                        Profile Information
                      </h3>
                      <p className="text-sm text-gray-500">Your account details</p>
                    </div>
                  </div>
                  
                  <div className="space-y-3">
                    <div className="flex items-center">
                      <User className="h-4 w-4 text-gray-400 mr-3" />
                      <span className="text-sm text-gray-600">Name:</span>
                      <span className="ml-2 text-sm font-medium text-gray-900">
                        {user.first_name} {user.last_name}
                      </span>
                    </div>
                    
                    <div className="flex items-center">
                      <Mail className="h-4 w-4 text-gray-400 mr-3" />
                      <span className="text-sm text-gray-600">Email:</span>
                      <span className="ml-2 text-sm font-medium text-gray-900">
                        {user.email}
                      </span>
                    </div>
                    
                    <div className="flex items-center">
                      <Phone className="h-4 w-4 text-gray-400 mr-3" />
                      <span className="text-sm text-gray-600">Mobile:</span>
                      <span className="ml-2 text-sm font-medium text-gray-900">
                        {user.mobile_number}
                      </span>
                    </div>
                    
                    <div className="flex items-center">
                      <Calendar className="h-4 w-4 text-gray-400 mr-3" />
                      <span className="text-sm text-gray-600">Joined:</span>
                      <span className="ml-2 text-sm font-medium text-gray-900">
                        {new Date(user.created_at).toLocaleDateString()}
                      </span>
                    </div>
                  </div>
                </div>

                {/* Account Status Card */}
                <div className="card p-6">
                  <div className="flex items-center mb-4">
                    <div className="h-12 w-12 bg-green-100 rounded-full flex items-center justify-center">
                      <Shield className="h-6 w-6 text-green-600" />
                    </div>
                    <div className="ml-4">
                      <h3 className="text-lg font-semibold text-gray-900">
                        Account Status
                      </h3>
                      <p className="text-sm text-gray-500">Security & verification</p>
                    </div>
                  </div>
                  
                  <div className="space-y-3">
                    <div className="flex items-center justify-between">
                      <span className="text-sm text-gray-600">Email Verified:</span>
                      <span className={`text-sm font-medium px-2 py-1 rounded-full ${
                        user.is_verified 
                          ? 'bg-green-100 text-green-800' 
                          : 'bg-red-100 text-red-800'
                      }`}>
                        {user.is_verified ? 'Verified' : 'Pending'}
                      </span>
                    </div>
                    
                    <div className="flex items-center justify-between">
                      <span className="text-sm text-gray-600">Role:</span>
                      <span className={`text-sm font-medium px-2 py-1 rounded-full ${
                        user.role === 'super_admin' 
                          ? 'bg-yellow-100 text-yellow-800' 
                          : user.role === 'admin'
                          ? 'bg-blue-100 text-blue-800'
                          : 'bg-gray-100 text-gray-800'
                      }`}>
                        {user.role.replace('_', ' ').toUpperCase()}
                      </span>
                    </div>
                    
                    <div className="flex items-center justify-between">
                      <span className="text-sm text-gray-600">Account Status:</span>
                      <span className="text-sm font-medium px-2 py-1 rounded-full bg-green-100 text-green-800">
                        Active
                      </span>
                    </div>
                  </div>
                </div>
              </div>

              {/* Quick Actions */}
              <div className="mt-8">
                <h3 className="text-lg font-semibold text-gray-900 mb-4">
                  Quick Actions
                </h3>
                <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                  <button className="card p-4 text-left hover:shadow-md transition-shadow">
                    <h4 className="font-medium text-gray-900 mb-2">Update Profile</h4>
                    <p className="text-sm text-gray-500">Edit your personal information</p>
                  </button>
                  
                  <button className="card p-4 text-left hover:shadow-md transition-shadow">
                    <h4 className="font-medium text-gray-900 mb-2">Change Password</h4>
                    <p className="text-sm text-gray-500">Update your account password</p>
                  </button>
                  
                  {user.role === 'super_admin' && (
                    <button 
                      onClick={() => window.location.href = '/admin'}
                      className="card p-4 text-left hover:shadow-md transition-shadow"
                    >
                      <h4 className="font-medium text-gray-900 mb-2">Admin Panel</h4>
                      <p className="text-sm text-gray-500">Manage users and system settings</p>
                    </button>
                  )}
                </div>
              </div>
            </div>
          </div>
        </div>
      </Layout>
    </ProtectedRoute>
  );
}
