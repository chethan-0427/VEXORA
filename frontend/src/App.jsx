import { useEffect, useState } from 'react'
import { load } from '@cashfreepayments/cashfree-js'
import './App.css'
import AdminDashboard from './AdminDashboard'
import API_BASE_URL from './api'

const categories = [
  'All Categories',
  'Mobiles',
  'Electronics',
  'Laptops',
  'Fashion',
  'Home & Kitchen',
  'Accessories',
]

function App() {
  const [products, setProducts] = useState([])
  const [loading, setLoading] = useState(true)
  const [notification, setNotification] = useState('')
  const [error, setError] = useState('')
  // PRODUCT DETAILS STATES
  const [selectedProduct, setSelectedProduct] = useState(null)
  const [selectedImage, setSelectedImage] = useState('')
  const [detailsLoading, setDetailsLoading] = useState(false)

  // CUSTOMER REVIEW STATES
  const [reviews, setReviews] = useState([])
  const [averageRating, setAverageRating] = useState(0)
  const [totalReviews, setTotalReviews] = useState(0)
  const [reviewsLoading, setReviewsLoading] = useState(false)
  const [reviewRating, setReviewRating] = useState(5)
  const [reviewComment, setReviewComment] = useState('')
  const [reviewSubmitting, setReviewSubmitting] = useState(false)
  const [editingReviewId, setEditingReviewId] = useState(null)

  // CART STATES
  const [cartItems, setCartItems] = useState([])
  const [cartTotal, setCartTotal] = useState(0)
  const [cartLoading, setCartLoading] = useState(false)
  const [showCart, setShowCart] = useState(false)

  // WISHLIST STATES
  const [wishlistItems, setWishlistItems] = useState([])
  const [wishlistLoading, setWishlistLoading] = useState(false)
  const [showWishlist, setShowWishlist] = useState(false)

  // CHECKOUT STATES
  const [showCheckout, setShowCheckout] = useState(false)
  const [shippingAddress, setShippingAddress] = useState('')
  const [phone, setPhone] = useState('')
  const [checkoutLoading, setCheckoutLoading] = useState(false)
  const [checkoutMode, setCheckoutMode] = useState('cart')
  const [checkoutProduct, setCheckoutProduct] = useState(null)
  const [pendingOrderId, setPendingOrderId] = useState(null)
  const [paymentResult, setPaymentResult] = useState(null)

  // Authentication states
  const [showLogin, setShowLogin] = useState(false)
  const [authMode, setAuthMode] = useState('login')
  const [registerName, setRegisterName] = useState('')
  const [registerPhone, setRegisterPhone] = useState('')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [loginError, setLoginError] = useState('')
  const [loginLoading, setLoginLoading] = useState(false)

  // ACCOUNT AND PROFILE STATES
  const [showAccountMenu, setShowAccountMenu] = useState(false)
  const [showProfile, setShowProfile] = useState(false)
  const [showOrders, setShowOrders] = useState(false)
  const [showAdminDashboard, setShowAdminDashboard] = useState(false)
  const [orders, setOrders] = useState([])
  const [ordersLoading, setOrdersLoading] = useState(false)
  const [ordersError, setOrdersError] = useState('')
  const [profileData, setProfileData] = useState({
    full_name: '',
    email: '',
    phone: '',
  })
  const [profileLoading, setProfileLoading] = useState(false)
  const [profileSaving, setProfileSaving] = useState(false)

  const [user, setUser] = useState(() => {
    try {
      return JSON.parse(localStorage.getItem('vexora_user') || 'null')
    } catch {
      return null
    }
  })

  // FETCH PRODUCTS
  useEffect(() => {
    fetch(`${API_BASE_URL}/api/products/`)
      .then((response) => {
        if (!response.ok) {
          throw new Error('Failed to fetch products')
        }
        return response.json()
      })
      .then((data) => {
        setProducts(data.products || [])
        setLoading(false)
      })
      .catch(() => {
        setError('Unable to load products. Please try again.')
        setLoading(false)
      })
  }, [])

  // VERIFY PAYMENT AFTER CASHFREE REDIRECT
  useEffect(() => {
    const verifyReturnedPayment = async () => {
      if (window.location.pathname !== '/payment/return') {
        return
      }

      const params = new URLSearchParams(window.location.search)
      const orderId = params.get('order_id')
      const token = localStorage.getItem('vexora_token')

      if (!orderId || !token) {
        setPaymentResult({
          status: 'failed',
          message: 'Unable to identify your order or login session.'
        })
        return
      }

      try {
        const response = await fetch(
          `${API_BASE_URL}/api/payments/${orderId}/verify`,
          {
            method: 'POST',
            headers: {
              Authorization: `Bearer ${token}`,
            },
          }
        )

        const data = await response.json()

        if (!response.ok && response.status !== 202) {
          throw new Error(data.message || 'Payment verification failed')
        }

        setPaymentResult({
          status: data.status,
          message: data.message,
          orderId,
        })

      } catch (err) {
        setPaymentResult({
          status: 'failed',
          message: err.message,
          orderId,
        })
      }
    }

    verifyReturnedPayment()
  }, [])

  // FETCH SINGLE PRODUCT DETAILS
  const handleViewProduct = async (productId) => {
    setDetailsLoading(true)
    setSelectedProduct(null)

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/products/${productId}`
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Unable to load product details')
      }

      setSelectedProduct(data.product)
      setSelectedImage(
        data.product.images?.[0] || data.product.image_url || ''
      )
      fetchProductReviews(productId)
      window.scrollTo({ top: 0, behavior: 'smooth' })
    } catch (err) {
      alert(err.message)
    } finally {
      setDetailsLoading(false)
    }
  }

  // FETCH PRODUCT REVIEWS
  const fetchProductReviews = async (productId) => {
    setReviewsLoading(true)

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/reviews/${productId}`
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Unable to load reviews')
      }

      setReviews(data.reviews || [])
      setAverageRating(data.average_rating || 0)
      setTotalReviews(data.total_reviews || 0)

    } catch (err) {
      setNotification(err.message)
    } finally {
      setReviewsLoading(false)
    }
  }

  // SUBMIT OR UPDATE PRODUCT REVIEW
  const handleSubmitReview = async (e) => {
    e.preventDefault()

    const token = localStorage.getItem('vexora_token')

    if (!token) {
      setShowLogin(true)
      return
    }

    setReviewSubmitting(true)

    try {
      const isEditing = editingReviewId !== null

      const response = await fetch(
        isEditing
          ? `${API_BASE_URL}/api/reviews/${editingReviewId}`
          : `${API_BASE_URL}/api/reviews/${selectedProduct.id}`,
        {
          method: isEditing ? 'PUT' : 'POST',
          headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${token}`,
          },
          body: JSON.stringify({
            rating: Number(reviewRating),
            comment: reviewComment,
          }),
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Unable to save review')
      }

      setReviewComment('')
      setReviewRating(5)
      setEditingReviewId(null)

      await fetchProductReviews(selectedProduct.id)

      setNotification(
        isEditing ? 'Review updated successfully!' : 'Review submitted successfully!'
      )
      setTimeout(() => setNotification(''), 3000)

    } catch (err) {
      setNotification(err.message)
      setTimeout(() => setNotification(''), 3000)
    } finally {
      setReviewSubmitting(false)
    }
  }

  // DELETE PRODUCT REVIEW
  const handleDeleteReview = async (reviewId) => {
    const token = localStorage.getItem('vexora_token')

    if (!token) {
      setShowLogin(true)
      return
    }

    if (!window.confirm('Are you sure you want to delete this review?')) {
      return
    }

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/reviews/${reviewId}`,
        {
          method: 'DELETE',
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Unable to delete review')
      }

      await fetchProductReviews(selectedProduct.id)

      setNotification('Review deleted successfully!')
      setTimeout(() => setNotification(''), 3000)

    } catch (err) {
      setNotification(err.message)
      setTimeout(() => setNotification(''), 3000)
    }
  }

  // USER LOGIN
  const handleLogin = async (e) => {
    e.preventDefault()
    setLoginError('')
    setLoginLoading(true)

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/auth/login`,
        {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({ identifier: email, password }),
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Login failed')
      }

      localStorage.setItem('vexora_token', data.access_token)
      localStorage.setItem('vexora_user', JSON.stringify(data.user))

      setUser(data.user)
      setShowLogin(false)
      setEmail('')
      setPassword('')
      setLoginError('')
    } catch (err) {
      setLoginError(err.message || 'Something went wrong. Please try again.')
    } finally {
      setLoginLoading(false)
    }
  }

  // USER REGISTRATION
  const handleRegister = async (e) => {
    e.preventDefault()
    setLoginError('')
    setLoginLoading(true)

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/auth/register`,
        {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify({
            full_name: registerName,
            email,
            phone: registerPhone,
            password,
          }),
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Registration failed')
      }

      setNotification('Account registered successfully! Please log in.')
      setAuthMode('login')
      setPassword('')
    } catch (err) {
      setLoginError(err.message || 'Registration failed. Please try again.')
    } finally {
      setLoginLoading(false)
    }
  }

  // FETCH CART
  const fetchCart = async () => {
    const token = localStorage.getItem('vexora_token')

    if (!token) return

    setCartLoading(true)

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/cart/`,
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Unable to load cart')
      }

      setCartItems(data.items || [])
      setCartTotal(Number(data.total_amount) || 0)
    } catch (err) {
      console.error('Cart error:', err.message)
    } finally {
      setCartLoading(false)
    }
  }

  // ADD PRODUCT TO CART
  const handleAddToCart = async (productId) => {
    const token = localStorage.getItem('vexora_token')

    if (!token) {
      setShowLogin(true)
      return
    }

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/cart/items`,
        {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${token}`,
          },
          body: JSON.stringify({
            product_id: productId,
            quantity: 1,
          }),
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Unable to add product')
      }

      await fetchCart()

      setNotification(data.message || 'Product added to cart successfully!')
      setTimeout(() => setNotification(''), 3000)
    } catch (err) {
      alert(err.message)
    }
  }

  // UPDATE CART QUANTITY
  const updateCartQuantity = async (productId, quantity) => {
    const token = localStorage.getItem('vexora_token')

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/cart/items/${productId}`,
        {
          method: 'PUT',
          headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${token}`,
          },
          body: JSON.stringify({ quantity }),
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Unable to update quantity')
      }

      await fetchCart()
    } catch (err) {
      setNotification(err.message)
      setTimeout(() => setNotification(''), 3000)
    }
  }

  // REMOVE PRODUCT FROM CART
  const removeCartItem = async (productId) => {
    const token = localStorage.getItem('vexora_token')

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/cart/items/${productId}`,
        {
          method: 'DELETE',
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Unable to remove product')
      }

      await fetchCart()

      setNotification('Product removed from cart')
      setTimeout(() => setNotification(''), 3000)
    } catch (err) {
      setNotification(err.message)
      setTimeout(() => setNotification(''), 3000)
    }
  }

  // FETCH WISHLIST
  const fetchWishlist = async () => {
    const token = localStorage.getItem('vexora_token')

    if (!token) return

    setWishlistLoading(true)

    try {
      const response = await fetch(`${API_BASE_URL}/api/wishlist/`, {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Unable to load wishlist')
      }

      setWishlistItems(data.wishlist || [])
    } catch (err) {
      setNotification(err.message)
      setTimeout(() => setNotification(''), 3000)
    } finally {
      setWishlistLoading(false)
    }
  }

  // ADD PRODUCT TO WISHLIST
  const handleAddToWishlist = async (productId) => {
    const token = localStorage.getItem('vexora_token')

    if (!token) {
      setShowLogin(true)
      return
    }

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/wishlist/${productId}`,
        {
          method: 'POST',
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Unable to add to wishlist')
      }

      await fetchWishlist()
      setNotification(data.message || 'Added to wishlist!')
      setTimeout(() => setNotification(''), 3000)
    } catch (err) {
      setNotification(err.message)
      setTimeout(() => setNotification(''), 3000)
    }
  }

  // REMOVE PRODUCT FROM WISHLIST
  const removeWishlistItem = async (productId) => {
    const token = localStorage.getItem('vexora_token')

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/wishlist/${productId}`,
        {
          method: 'DELETE',
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Unable to remove from wishlist')
      }

      await fetchWishlist()
      setNotification('Product removed from wishlist')
      setTimeout(() => setNotification(''), 3000)
    } catch (err) {
      setNotification(err.message)
      setTimeout(() => setNotification(''), 3000)
    }
  }

  // SUBMIT CHECKOUT
  const handleCheckout = async (e) => {
    e.preventDefault()

    const token = localStorage.getItem('vexora_token')

    if (!token) {
      setShowLogin(true)
      return
    }

    setCheckoutLoading(true)

    try {
      // UPDATE CUSTOMER PHONE
      const profileResponse = await fetch(
        `${API_BASE_URL}/api/auth/profile`,
        {
          method: 'PUT',
          headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${token}`,
          },
          body: JSON.stringify({ phone }),
        }
      )

      const profileData = await profileResponse.json()

      if (!profileResponse.ok) {
        throw new Error(profileData.message || 'Unable to update phone')
      }

      // CREATE ORDER ONLY IF ONE DOES NOT ALREADY EXIST
      let orderId = pendingOrderId

      if (!orderId) {
        const orderPayload = {
          shipping_address: shippingAddress,
        }

        if (checkoutMode === 'buyNow' && checkoutProduct) {
          orderPayload.product_id = checkoutProduct.id
          orderPayload.quantity = 1
        }

        const orderResponse = await fetch(
          `${API_BASE_URL}/api/orders/`,
          {
            method: 'POST',
            headers: {
              'Content-Type': 'application/json',
              Authorization: `Bearer ${token}`,
            },
            body: JSON.stringify(orderPayload),
          }
        )

        const orderData = await orderResponse.json()

        if (!orderResponse.ok) {
          throw new Error(orderData.message || 'Unable to place order')
        }

        orderId = orderData.order.id
        setPendingOrderId(orderId)
      }

      // CREATE CASHFREE PAYMENT SESSION
      const paymentResponse = await fetch(
        `${API_BASE_URL}/api/payments/${orderId}`,
        {
          method: 'POST',
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )

      const paymentData = await paymentResponse.json()

      if (!paymentResponse.ok) {
        throw new Error(paymentData.message || 'Unable to start payment')
      }

      // OPEN CASHFREE CHECKOUT
      const cashfree = await load({ mode: 'sandbox' })

      await cashfree.checkout({
        paymentSessionId: paymentData.payment.payment_session_id,
        redirectTarget: '_self',
      })

    } catch (err) {
      setNotification(err.message)
      setTimeout(() => setNotification(''), 4000)
    } finally {
      setCheckoutLoading(false)
    }
  }

  // OPEN CHECKOUT
  const handleOpenCheckout = async (mode, product = null) => {
    const token = localStorage.getItem('vexora_token')

    if (!token) {
      setShowLogin(true)
      return
    }

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/auth/profile`,
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Unable to load profile')
      }

      setPhone(data.user.phone || '')
      setCheckoutMode(mode)
      setCheckoutProduct(product)
      setPendingOrderId(null)
      setShowCart(false)
      setShowCheckout(true)

      window.scrollTo({ top: 0, behavior: 'smooth' })

    } catch (err) {
      setNotification(err.message)
      setTimeout(() => setNotification(''), 3000)
    }
  }

  // OPEN CUSTOMER ORDERS
  const handleOpenOrders = async () => {
    const token = localStorage.getItem('vexora_token')

    if (!token) {
      setNotification('Please login to view your orders')
      setTimeout(() => setNotification(''), 3000)
      return
    }

    setShowAccountMenu(false)
    setShowProfile(false)
    setShowOrders(true)
    setOrdersLoading(true)
    setOrdersError('')
    setOrders([])

    try {
      const response = await fetch(`${API_BASE_URL}/api/orders/`, {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Failed to load orders')
      }

      setOrders(data.orders || [])
    } catch (err) {
      setOrdersError(err.message)
    } finally {
      setOrdersLoading(false)
    }
  }

  // CANCEL CUSTOMER ORDER
  const handleCancelOrder = async (orderId) => {
    const confirmed = window.confirm(
      'Are you sure you want to cancel this order?'
    )

    if (!confirmed) return

    const token = localStorage.getItem('vexora_token')

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/orders/${orderId}/cancel`,
        {
          method: 'PUT',
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Unable to cancel order')
      }

      setNotification('Order cancelled successfully!')
      setTimeout(() => setNotification(''), 3000)

      await handleOpenOrders()
    } catch (err) {
      setNotification(err.message)
      setTimeout(() => setNotification(''), 3000)
    }
  }

  // OPEN CUSTOMER PROFILE
  const handleOpenProfile = async () => {
    const token = localStorage.getItem('vexora_token')

    if (!token) {
      setShowLogin(true)
      return
    }

    setProfileLoading(true)
    setShowAccountMenu(false)

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/auth/profile`,
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Unable to load profile')
      }

      setProfileData({
        full_name: data.user.full_name || '',
        email: data.user.email || '',
        phone: data.user.phone || '',
      })

      setShowProfile(true)
    } catch (err) {
      setNotification(err.message)
      setTimeout(() => setNotification(''), 3000)
    } finally {
      setProfileLoading(false)
    }
  }

  // SAVE CUSTOMER PROFILE
  const handleSaveProfile = async (e) => {
    e.preventDefault()

    const token = localStorage.getItem('vexora_token')

    if (!/^\d{10}$/.test(profileData.phone)) {
      setNotification('Enter a valid 10-digit phone number')
      setTimeout(() => setNotification(''), 3000)
      return
    }

    setProfileSaving(true)

    try {
      const response = await fetch(
        `${API_BASE_URL}/api/auth/profile`,
        {
          method: 'PUT',
          headers: {
            'Content-Type': 'application/json',
            Authorization: `Bearer ${token}`,
          },
          body: JSON.stringify({
            full_name: profileData.full_name,
            phone: profileData.phone,
          }),
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Unable to update profile')
      }

      setUser(data.user)
      localStorage.setItem('vexora_user', JSON.stringify(data.user))

      setShowProfile(false)
      setNotification('Profile updated successfully!')
      setTimeout(() => setNotification(''), 3000)
    } catch (err) {
      setNotification(err.message)
      setTimeout(() => setNotification(''), 3000)
    } finally {
      setProfileSaving(false)
    }
  }

  // CUSTOMER LOGOUT
  const handleLogout = () => {
    localStorage.removeItem('vexora_token')
    localStorage.removeItem('vexora_user')

    setUser(null)
    setCartItems([])
    setCartTotal(0)
    setShowAccountMenu(false)
    setShowProfile(false)

    setNotification('Logged out successfully')
    setTimeout(() => setNotification(''), 3000)
  }

  // BACK TO HOMEPAGE
  const handleBackToShopping = () => {
    setSelectedProduct(null)
    window.scrollTo({ top: 0, behavior: 'smooth' })
  }


  return (
    <main>
      {showAdminDashboard && user?.role === 'admin' ? (
        <AdminDashboard
          onBack={() => setShowAdminDashboard(false)}
        />
      ) : (
        <>
          {notification && (
            <div className="success-toast">
              ✓ {notification}
            </div>
          )}
          {/* LOGIN / REGISTER POPUP */}
          {showLogin && (
            <div
              className="login-overlay"
              onClick={() => {
                setShowLogin(false)
                setLoginError('')
                setAuthMode('login')
              }}
            >
              <form
                className="login-form"
                onSubmit={authMode === 'login' ? handleLogin : handleRegister}
                onClick={(e) => e.stopPropagation()}
              >
                <button
                  type="button"
                  className="close-login"
                  onClick={() => {
                    setShowLogin(false)
                    setLoginError('')
                    setAuthMode('login')
                  }}
                >
                  ✕
                </button>

                <h2>{authMode === 'login' ? 'Welcome to VEXORA' : 'Create an Account'}</h2>
                <p>{authMode === 'login' ? 'Login to your account' : 'Join VEXORA for smart shopping'}</p>

                {authMode === 'register' && (
                  <>
                    <input
                      type="text"
                      placeholder="Full Name"
                      value={registerName}
                      onChange={(e) => setRegisterName(e.target.value)}
                      required
                    />
                    <input
                      type="tel"
                      placeholder="Phone Number (e.g. 9876543210)"
                      value={registerPhone}
                      onChange={(e) => setRegisterPhone(e.target.value)}
                      required
                    />
                  </>
                )}

                <input
                  type="text"
                  placeholder="Email address or mobile number"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  required
                />

                <input
                  type="password"
                  placeholder="Password"
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  required
                />

                {loginError && (
                  <p className="login-error">{loginError}</p>
                )}

                <button type="submit" disabled={loginLoading}>
                  {loginLoading
                    ? (authMode === 'login' ? 'LOGGING IN...' : 'REGISTERING...')
                    : (authMode === 'login' ? 'LOGIN' : 'REGISTER')}
                </button>

                <div style={{ textAlign: 'center', marginTop: '10px', fontSize: '13px' }}>
                  {authMode === 'login' ? (
                    <span>
                      Don't have an account?{' '}
                      <button
                        type="button"
                        style={{ background: 'none', border: 'none', color: '#2563eb', cursor: 'pointer', fontWeight: 600, padding: 0 }}
                        onClick={() => { setAuthMode('register'); setLoginError(''); }}
                      >
                        Create an account
                      </button>
                    </span>
                  ) : (
                    <span>
                      Already have an account?{' '}
                      <button
                        type="button"
                        style={{ background: 'none', border: 'none', color: '#2563eb', cursor: 'pointer', fontWeight: 600, padding: 0 }}
                        onClick={() => { setAuthMode('login'); setLoginError(''); }}
                      >
                        Login here
                      </button>
                    </span>
                  )}
                </div>
              </form>
            </div>
          )}

          <div className="top-strip">
            Free delivery on selected orders | Easy returns | Secure payments
          </div>

          <header className="main-header">
            <a href="#" className="brand" onClick={handleBackToShopping}>
              VEXORA<span>.</span>
            </a>

            <div className="search-box">
              <input
                type="text"
                placeholder="Search for products, brands and more..."
              />
              <button>Search</button>
            </div>

            <div className="header-actions">
              {user ? (
                <div className="account-container">
                  <button
                    className="account-button"
                    onClick={() => setShowAccountMenu(!showAccountMenu)}
                  >
                    Hello, {user.full_name} ▾
                  </button>

                  {showAccountMenu && (
                    <div className="account-dropdown">
                      <button onClick={handleOpenProfile}>
                        My Profile
                      </button>

                      <button onClick={handleOpenOrders}>
                        My Orders
                      </button>

                      {user?.role === 'admin' && (
                        <button
                          onClick={() => {
                            setShowAdminDashboard(true)
                            setShowAccountMenu(false)
                          }}
                        >
                          Admin Dashboard
                        </button>
                      )}

                      <button onClick={handleLogout}>
                        Logout
                      </button>
                    </div>
                  )}
                </div>
              ) : (
                <button onClick={() => setShowLogin(true)}>
                  Login
                </button>
              )}

              <button
                onClick={() => {
                  const token = localStorage.getItem('vexora_token')

                  if (!token) {
                    setShowLogin(true)
                    return
                  }

                  setShowWishlist(true)
                  setShowCart(false)
                  fetchWishlist()
                }}
              >
                ♡ Wishlist ({wishlistItems.length})
              </button>

              <button
                onClick={() => {
                  setShowCart(true)
                  fetchCart()
                }}
              >
                🛒 Cart ({cartItems.length})
              </button>
            </div>
          </header>

          <nav className="category-nav">
            {categories.map((category) => (
              <a
                href="#products"
                key={category}
                onClick={handleBackToShopping}
              >
                {category}
              </a>
            ))}
          </nav>

          {/* PRODUCT DETAILS PAGE */}
          {paymentResult ? (
            <section className="payment-result-page">
              <div className="payment-result-card">
                <h1>
                  {paymentResult.status === 'success'
                    ? 'Payment Successful!'
                    : paymentResult.status === 'pending'
                      ? 'Payment Pending'
                      : 'Payment Verification Failed'}
                </h1>

                <p>{paymentResult.message}</p>

                {paymentResult.orderId && (
                  <p>Order ID: {paymentResult.orderId}</p>
                )}

                <button
                  type="button"
                  onClick={() => {
                    setPaymentResult(null)
                    window.history.replaceState({}, '', '/')
                    setShowCheckout(false)
                    setShowCart(false)
                  }}
                >
                  CONTINUE SHOPPING
                </button>
              </div>
            </section>
          ) : showWishlist ? (
            <section className="cart-page">
              <div className="cart-heading">
                <h1>♡ My Wishlist</h1>
                <p>{wishlistItems.length} saved products</p>
              </div>

              <button
                className="back-shopping"
                onClick={() => setShowWishlist(false)}
              >
                ← Back to Shopping
              </button>

              {wishlistLoading ? (
                <p>Loading your wishlist...</p>
              ) : wishlistItems.length === 0 ? (
                <div className="empty-cart">
                  <h2>Your wishlist is empty!</h2>
                  <p>Save products here to find them easily later.</p>
                  <button onClick={() => setShowWishlist(false)}>
                    START SHOPPING
                  </button>
                </div>
              ) : (
                <div className="cart-items">
                  {wishlistItems.map((item) => (
                    <div className="cart-item" key={item.product_id}>
                      <img
                        src={item.image_url}
                        alt={item.product_name}
                      />

                      <div className="cart-item-details">
                        <h3>{item.product_name}</h3>
                        <p>{item.description}</p>
                        <strong>₹{Number(item.price).toLocaleString('en-IN')}</strong>

                        <div className="cart-item-actions">
                          <button
                            onClick={() => handleAddToCart(item.product_id)}
                          >
                            ADD TO CART
                          </button>

                          <button
                            onClick={() => removeWishlistItem(item.product_id)}
                          >
                            REMOVE
                          </button>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </section>
          ) : showCart ? (
            <section className="cart-page">
              <div className="cart-heading">
                <h1>Shopping Cart</h1>
                <p>{cartItems.length} different products in your cart</p>
              </div>

              {cartLoading ? (
                <p>Loading your cart...</p>
              ) : cartItems.length === 0 ? (
                <div className="empty-cart">
                  <h2>Your cart is empty!</h2>
                  <p>Looks like you haven't added anything yet.</p>
                  <button onClick={() => setShowCart(false)}>
                    CONTINUE SHOPPING
                  </button>
                </div>
              ) : (
                <div className="cart-layout">
                  <div className="cart-items">
                    {cartItems.map((item) => (
                      <div className="cart-item" key={item.product_id}>
                        <img
                          src={item.image_url}
                          alt={item.product_name}
                        />

                        <div className="cart-item-info">
                          <h3>{item.product_name}</h3>

                          <p>
                            ₹{Number(item.price).toLocaleString('en-IN')}
                          </p>

                          <div className="quantity-controls">
                            <button
                              disabled={item.quantity <= 1}
                              onClick={() =>
                                updateCartQuantity(
                                  item.product_id,
                                  item.quantity - 1
                                )
                              }
                            >
                              −
                            </button>

                            <span>{item.quantity}</span>

                            <button
                              disabled={item.quantity >= item.stock_quantity}
                              onClick={() =>
                                updateCartQuantity(
                                  item.product_id,
                                  item.quantity + 1
                                )
                              }
                            >
                              +
                            </button>
                          </div>

                          <button
                            className="remove-cart-item"
                            onClick={() => removeCartItem(item.product_id)}
                          >
                            Remove
                          </button>
                        </div>

                        <strong className="cart-item-total">
                          ₹{Number(item.item_total).toLocaleString('en-IN')}
                        </strong>
                      </div>
                    ))}
                  </div>

                  <div className="cart-summary">
                    <h2>Price Details</h2>

                    <div>
                      <span>Subtotal</span>
                      <strong>
                        ₹{Number(cartTotal).toLocaleString('en-IN')}
                      </strong>
                    </div>

                    <div>
                      <span>Delivery</span>
                      <strong>FREE</strong>
                    </div>

                    <hr />

                    <div>
                      <strong>Total Amount</strong>
                      <strong>
                        ₹{Number(cartTotal).toLocaleString('en-IN')}
                      </strong>
                    </div>

                    <button
                      type="button"
                      className="checkout-button"
                      onClick={() => handleOpenCheckout('cart')}
                    >
                      PROCEED TO CHECKOUT
                    </button>

                    <button
                      type="button"
                      className="continue-shopping"
                      onClick={() => setShowCart(false)}
                    >
                      CONTINUE SHOPPING
                    </button>
                  </div>
                </div>
              )}
            </section>
          ) : showCheckout ? (
            <section className="checkout-page">
              <button
                type="button"
                className="back-shopping"
                onClick={() => {
                  setShowCheckout(false)
                  if (checkoutMode === 'cart') {
                    setShowCart(true)
                  }
                }}
              >
                ← Back
              </button>

              <div className="checkout-container">
                <h1>Checkout</h1>
                <p>Enter your delivery details to continue.</p>

                <form onSubmit={handleCheckout}>
                  <div className="checkout-field">
                    <label>Phone Number</label>
                    <input
                      type="tel"
                      value={phone}
                      onChange={(e) => setPhone(e.target.value)}
                      placeholder="Enter your phone number"
                      required
                    />
                  </div>

                  <div className="checkout-field">
                    <label>Shipping Address</label>
                    <textarea
                      value={shippingAddress}
                      onChange={(e) => setShippingAddress(e.target.value)}
                      placeholder="Enter your complete delivery address"
                      rows="4"
                      required
                    />
                  </div>

                  <div className="checkout-payment-info">
                    <h3>Payment Method</h3>
                    <p>Online payment (Cashfree Sandbox Testing)</p>
                  </div>

                  <button
                    type="submit"
                    className="checkout-button"
                    disabled={checkoutLoading}
                  >
                    {checkoutLoading
                      ? 'PROCESSING...'
                      : 'CONTINUE TO PAYMENT'}
                  </button>
                </form>
              </div>
            </section>
          ) : showOrders ? (
            <section className="orders-page">
              <button
                className="back-shopping"
                onClick={() => setShowOrders(false)}
              >
                ← Back to Shopping
              </button>

              <div className="orders-container">
                <h1>My Orders</h1>
                <p className="orders-subtitle">
                  Track and manage your purchases.
                </p>

                {ordersLoading ? (
                  <p>Loading your orders...</p>
                ) : ordersError ? (
                  <div className="empty-orders">
                    <h2>Unable to load orders</h2>
                    <p>{ordersError}</p>
                    <button onClick={handleOpenOrders}>
                      TRY AGAIN
                    </button>
                  </div>
                ) : orders.length === 0 ? (
                  <div className="empty-orders">
                    <h2>No orders yet</h2>
                    <p>Your orders will appear here once you make a purchase.</p>
                    <button onClick={() => setShowOrders(false)}>
                      START SHOPPING
                    </button>
                  </div>
                ) : (
                  <div className="orders-list">
                    {orders.map((order) => (
                      <div className="order-card" key={order.id}>
                        <div className="order-card-header">
                          <div>
                            <h3>{order.order_number}</h3>
                            <span>
                              {new Date(order.created_at).toLocaleDateString('en-IN')}
                            </span>
                          </div>

                          <span className={`order-status ${order.status}`}>
                            {order.status}
                          </span>
                        </div>

                        <div className="order-items">
                          {order.items.map((item, index) => (
                            <div className="order-item" key={index}>
                              <span>{item.product_name}</span>
                              <span>Qty: {Number(item.quantity)}</span>
                              <strong>
                                {'₹'}{Number(item.price * item.quantity).toLocaleString('en-IN')}
                              </strong>
                            </div>
                          ))}
                        </div>

                        <div className="order-card-footer">
                          <div>
                            <span>Payment: </span>
                            <strong>{order.payment_status}</strong>
                          </div>

                          <div>
                            <span>Total Amount: </span>
                            <strong>
                              {'₹'}{Number(order.total_amount).toLocaleString('en-IN')}
                            </strong>
                          </div>
                        </div>

                        {order.status === 'pending' && order.payment_status !== 'paid' && (
                          <button
                            className="cancel-order-button"
                            onClick={() => handleCancelOrder(order.id)}
                          >
                            CANCEL ORDER
                          </button>
                        )}
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </section>
          ) : showProfile ? (
            <section className="profile-page">
              <button
                className="back-shopping"
                onClick={() => setShowProfile(false)}
              >
                ← Back to Shopping
              </button>

              <div className="profile-card">
                <h1>My Profile</h1>
                <p>Manage your VEXORA account details.</p>

                {profileLoading ? (
                  <p>Loading profile...</p>
                ) : (
                  <form onSubmit={handleSaveProfile}>
                    <label>Full Name</label>
                    <input
                      type="text"
                      value={profileData.full_name}
                      onChange={(e) =>
                        setProfileData({
                          ...profileData,
                          full_name: e.target.value,
                        })
                      }
                      required
                    />

                    <label>Email Address</label>
                    <input
                      type="email"
                      value={profileData.email}
                      readOnly
                    />

                    <label>Mobile Number</label>
                    <input
                      type="tel"
                      value={profileData.phone}
                      onChange={(e) =>
                        setProfileData({
                          ...profileData,
                          phone: e.target.value,
                        })
                      }
                      maxLength="10"
                      required
                    />

                    <button type="submit" disabled={profileSaving}>
                      {profileSaving ? 'SAVING...' : 'SAVE CHANGES'}
                    </button>
                  </form>
                )}
              </div>
            </section>
          ) : selectedProduct ? (
            <section className="product-details-page">
              <button
                className="back-shopping"
                onClick={handleBackToShopping}
              >
                ← Back to Shopping
              </button>

              <div className="product-details-container">
                <div className="details-gallery">
                  <div className="details-image-box">
                    <img
                      src={selectedImage || selectedProduct.image_url}
                      alt={selectedProduct.name}
                    />
                  </div>

                  <div className="details-thumbnails">
                    {(selectedProduct.images?.length
                      ? selectedProduct.images
                      : [selectedProduct.image_url]
                    ).map((image, index) => (
                      <button
                        key={index}
                        className={`thumbnail ${selectedImage === image ? 'active' : ''}`}
                        onClick={() => setSelectedImage(image)}
                      >
                        <img src={image} alt={`${selectedProduct.name} ${index + 1}`} />
                      </button>
                    ))}
                  </div>
                </div>

                <div className="details-info">
                  <p className="details-label">VEXORA PRODUCT</p>

                  <h1>{selectedProduct.name}</h1>

                  <div className="details-rating">
                    <span>
                      {averageRating > 0
                        ? `★ ${averageRating.toFixed(1)} / 5`
                        : 'No ratings yet'}
                    </span>
                    <span>({totalReviews} reviews)</span>
                  </div>

                  <hr />

                  <p className="details-price-label">Special Price</p>

                  <h2 className="details-price">
                    ₹{Number(selectedProduct.price).toLocaleString('en-IN')}
                  </h2>

                  <p className="details-stock">
                    {selectedProduct.stock_quantity > 0
                      ? `✓ In Stock (${selectedProduct.stock_quantity} available)`
                      : 'Currently Out of Stock'}
                  </p>

                  <div className="details-description">
                    <h3>Product Description</h3>
                    <p>
                      {selectedProduct.description ||
                        'Product description is currently unavailable.'}
                    </p>
                  </div>

                  <div className="details-specifications">
                    <h3>Product Information</h3>

                    <div>
                      <span>Product Name</span>
                      <strong>{selectedProduct.name}</strong>
                    </div>

                    <div>
                      <span>SKU</span>
                      <strong>{selectedProduct.sku}</strong>
                    </div>

                    <div>
                      <span>Category ID</span>
                      <strong>{selectedProduct.category_id}</strong>
                    </div>

                    <div>
                      <span>Availability</span>
                      <strong>
                        {selectedProduct.stock_quantity > 0
                          ? 'Available'
                          : 'Out of Stock'}
                      </strong>
                    </div>
                  </div>

                  <div className="details-buttons">
                    <button
                      className="details-add-cart"
                      disabled={selectedProduct.stock_quantity <= 0}
                      onClick={() => handleAddToCart(selectedProduct.id)}
                    >
                      ADD TO CART
                    </button>
                    <button
                      className="details-wishlist"
                      onClick={() => handleAddToWishlist(selectedProduct.id)}
                    >
                      ♡ ADD TO WISHLIST
                    </button>
                    <button
                      className="details-buy-now"
                      onClick={() => handleOpenCheckout('buyNow', selectedProduct)}
                      disabled={selectedProduct.stock_quantity <= 0}
                    >
                      BUY NOW
                    </button>
                  </div>
                </div>
              </div>

              {/* CUSTOMER REVIEWS */}
              <div className="reviews-section">
                <h2>Customer Reviews</h2>

                {reviewsLoading ? (
                  <p>Loading reviews...</p>
                ) : reviews.length === 0 ? (
                  <p>No reviews yet. Be the first to review this product!</p>
                ) : (
                  <div className="reviews-list">
                    {reviews.map((review) => (
                      <div className="review-card" key={review.review_id}>
                        <strong>{review.customer_name}</strong>

                        <p className="review-stars">
                          {'★'.repeat(review.rating)}
                          {'☆'.repeat(5 - review.rating)}
                        </p>

                        <p>{review.comment}</p>

                        <small>
                          {new Date(review.created_at).toLocaleDateString('en-IN')}
                        </small>

                        {user && Number(review.user_id) === Number(user.id) && (
                          <div className="review-actions">
                            <button
                              type="button"
                              onClick={() => {
                                setEditingReviewId(review.review_id)
                                setReviewRating(review.rating)
                                setReviewComment(review.comment)
                              }}
                            >
                              Edit
                            </button>

                            <button
                              type="button"
                              onClick={() => handleDeleteReview(review.review_id)}
                            >
                              Delete
                            </button>
                          </div>
                        )}
                      </div>
                    ))}
                  </div>
                )}

                <form className="review-form" onSubmit={handleSubmitReview}>
                  <h3>{editingReviewId ? 'Edit Your Review' : 'Write a Review'}</h3>

                  <label>Your Rating</label>
                  <select
                    value={reviewRating}
                    onChange={(e) => setReviewRating(Number(e.target.value))}
                  >
                    <option value={5}>5 - Excellent</option>
                    <option value={4}>4 - Very Good</option>
                    <option value={3}>3 - Good</option>
                    <option value={2}>2 - Average</option>
                    <option value={1}>1 - Poor</option>
                  </select>

                  <label>Your Review</label>
                  <textarea
                    value={reviewComment}
                    onChange={(e) => setReviewComment(e.target.value)}
                    placeholder="Share your experience with this product..."
                    maxLength={1000}
                    required
                  />

                  <button type="submit" disabled={reviewSubmitting}>
                    {reviewSubmitting
                      ? 'Saving...'
                      : editingReviewId
                        ? 'Update Review'
                        : 'Submit Review'}
                  </button>
                </form>
              </div>
            </section>
          ) : detailsLoading ? (
            <div className="details-loading">
              Loading product details...
            </div>
          ) : (
            <>
              {/* HOMEPAGE */}
              <section className="hero-banner">
                <div className="banner-content">
                  <p>THE BIG SHOPPING EVENT</p>
                  <h1>Everything you need. All in one place.</h1>
                  <span>
                    Discover deals across your favourite categories.
                  </span>
                  <a href="#products">SHOP NOW →</a>
                </div>

                <div className="banner-side">
                  <span>VEXORA</span>
                  <strong>
                    BIG
                    <br />
                    DEALS.
                  </strong>
                </div>
              </section>

              <section className="benefits">
                <div>🚚 <span>Fast Delivery</span></div>
                <div>↩ <span>Easy Returns</span></div>
                <div>🔒 <span>Secure Payments</span></div>
                <div>✓ <span>Quality Products</span></div>
              </section>

              <section className="products-section" id="products">
                <div className="section-title">
                  <div>
                    <p>HANDPICKED FOR YOU</p>
                    <h2>Our Products</h2>
                  </div>

                  <a href="#products">View all →</a>
                </div>

                {loading && <p>Loading products...</p>}
                {error && <p>{error}</p>}

                {!loading && !error && products.length === 0 && (
                  <p>No products available right now.</p>
                )}

                <div className="product-grid">
                  {products.map((product) => (
                    <article
                      className="product-card clickable-product"
                      key={product.id}
                      onClick={() => handleViewProduct(product.id)}
                      onKeyDown={(e) => {
                        if (e.key === 'Enter' || e.key === ' ') {
                          e.preventDefault()
                          handleViewProduct(product.id)
                        }
                      }}
                      role="button"
                      tabIndex={0}
                    >
                      <div className="product-image">
                        <img
                          src={product.image_url}
                          alt={product.name}
                          onError={(e) => {
                            e.currentTarget.style.display = 'none'
                          }}
                        />
                      </div>

                      <div className="product-details">
                        <h3>{product.name}</h3>

                        <div className="price-row">
                          <strong>
                            ₹{Number(product.price).toLocaleString('en-IN')}
                          </strong>
                        </div>

                        <p>Stock available: {product.stock_quantity}</p>

                        <button
                          className="add-cart"
                          disabled={product.stock_quantity <= 0}
                          onClick={(e) => {
                            e.stopPropagation()
                            handleAddToCart(product.id)
                          }}
                        >
                          ADD TO CART
                        </button>
                      </div>
                    </article>
                  ))}
                </div>
              </section>

              <section className="category-section">
                <div className="section-title">
                  <div>
                    <p>EXPLORE VEXORA</p>
                    <h2>Shop by category</h2>
                  </div>
                </div>

                <div className="category-cards">
                  <a href="#products">
                    Mobiles & Tablets <span>→</span>
                  </a>
                  <a href="#products">
                    Computers & Laptops <span>→</span>
                  </a>
                  <a href="#products">
                    Audio & Accessories <span>→</span>
                  </a>
                  <a href="#products">
                    Home & Appliances <span>→</span>
                  </a>
                </div>
              </section>

              <footer className="footer">
                <div>
                  <a href="#" className="brand">
                    VEXORA<span>.</span>
                  </a>
                  <p>Your everyday shopping destination.</p>
                </div>

                <span>© 2026 VEXORA. All rights reserved.</span>
              </footer>
            </>
          )}
        </>
      )}
    </main>
  )
}

export default App
