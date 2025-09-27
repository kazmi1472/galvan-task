import React from 'react';
import { useAuth } from '@/contexts/AuthContext';
import { useRouter } from 'next/router';
import { useEffect } from 'react';

interface ProtectedRouteProps {
  children: React.ReactNode;
  requireAuth?: boolean;
  requireAdmin?: boolean;
  requireSuperAdmin?: boolean;
}

const ProtectedRoute: React.FC<ProtectedRouteProps> = ({
  children,
  requireAuth = true,
  requireAdmin = false,
  requireSuperAdmin = false,
}) => {
  const { user, loading } = useAuth();
  const router = useRouter();

  useEffect(() => {
    if (loading) return;

    if (requireAuth && !user) {
      router.push('/login');
      return;
    }

    if (user && !user.is_verified) {
      router.push('/verify-email');
      return;
    }

    if (requireSuperAdmin && user?.role !== 'super_admin') {
      router.push('/dashboard');
      return;
    }

    if (requireAdmin && !['admin', 'super_admin'].includes(user?.role || '')) {
      router.push('/dashboard');
      return;
    }
  }, [user, loading, router, requireAuth, requireAdmin, requireSuperAdmin]);

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="spinner"></div>
      </div>
    );
  }

  if (requireAuth && !user) {
    return null;
  }

  if (user && !user.is_verified) {
    return null;
  }

  if (requireSuperAdmin && user?.role !== 'super_admin') {
    return null;
  }

  if (requireAdmin && !['admin', 'super_admin'].includes(user?.role || '')) {
    return null;
  }

  return <>{children}</>;
};

export default ProtectedRoute;
