import { useEffect, useState } from 'react'
import './AdminDashboard.css'
import API_BASE_URL from './api'

const API = `${API_BASE_URL}/api/admin`
const PRODUCT_API = `${API_BASE_URL}/api/products`
const CATEGORY_API = `${API_BASE_URL}/api/categories`

function AdminDashboard({ onBack }) {
  const [activeTab, setActiveTab] = useState('Overview')
  const [stats, setStats] = useState({})
  const [orders, setOrders] = useState([])
  const [inventory, setInventory] = useState([])
  const [customers, setCustomers] = useState([])
  const [lowStock, setLowStock] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [message, setMessage] = useState('')

  const [categories, setCategories] = useState([])
  const [categoryForm, setCategoryForm] = useState({
    name: '',
    description: ''
  })

  const [showProductForm, setShowProductForm] = useState(false)
  const [editingProduct, setEditingProduct] = useState(null)

  const emptyProductForm = {
    name: '',
    description: '',
    price: '',
    image_url: '',
    stock_quantity: '',
    sku: '',
    additional_images: '',
    category_id: ''
  }

  const [productForm, setProductForm] = useState(emptyProductForm)

  // ADMIN API REQUEST
  const request = async (endpoint, options = {}) => {
    const response = await fetch(`${API}/${endpoint}`, {
      ...options,
      headers: {
        Authorization: `Bearer ${localStorage.getItem('vexora_token')}`,
        'Content-Type': 'application/json',
        ...options.headers
      }
    })

    const data = await response.json()

    if (!response.ok) {
      throw new Error(data.message || 'Request failed')
    }

    return data
  }

  // LOAD DASHBOARD DATA
  const loadDashboard = async () => {
    setLoading(true)
    setError('')

    try {
      const [dashboard, recent, stock, inventoryData, customerData, orderData] =
        await Promise.all([
          request('dashboard'),
          request('recent-orders'),
          request('low-stock'),
          request('inventory'),
          request('customers'),
          request('orders')
        ])

      setStats(dashboard.dashboard)
      setOrders(orderData.orders)
      setInventory(inventoryData.inventory)
      setCustomers(customerData.customers)
      setLowStock(stock.products)

    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  // LOAD CATEGORIES
  const loadCategories = async () => {
    try {
      const response = await fetch(CATEGORY_API)
      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Could not load categories')
      }

      setCategories(data.categories || [])

    } catch (err) {
      setMessage(err.message)
    }
  }

  // ADD CATEGORY
  const addCategory = async (e) => {
    e.preventDefault()

    try {
      const response = await fetch(`${CATEGORY_API}/`, {
        method: 'POST',
        headers: {
          Authorization: `Bearer ${localStorage.getItem('vexora_token')}`,
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(categoryForm)
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Could not add category')
      }

      setMessage('Category added successfully!')
      setCategoryForm({
        name: '',
        description: ''
      })

      await loadCategories()

    } catch (err) {
      setMessage(err.message)
    }
  }

  useEffect(() => {
    loadDashboard()
    loadCategories()
  }, [])

  // UPDATE ORDER
  const updateOrder = async (id, status) => {
    try {
      await request(`orders/${id}/status`, {
        method: 'PUT',
        body: JSON.stringify({ status })
      })

      setMessage(`Order #${id} updated successfully`)
      await loadDashboard()

    } catch (err) {
      setMessage(err.message)
    }
  }

  // UPDATE STOCK
  const updateStock = async (id, quantity) => {
    const stock = Number(quantity)

    if (!Number.isInteger(stock) || stock < 0) {
      setMessage('Enter a valid stock quantity')
      return
    }

    try {
      await request(`inventory/${id}`, {
        method: 'PUT',
        body: JSON.stringify({
          stock_quantity: stock
        })
      })

      setMessage('Inventory updated successfully')
      await loadDashboard()

    } catch (err) {
      setMessage(err.message)
    }
  }

  // RESET PRODUCT FIELDS
  const resetProductForm = () => {
    setProductForm({ ...emptyProductForm })
    setEditingProduct(null)
  }

  // OPEN ADD PRODUCT FORM
  const openAddProductForm = () => {
    resetProductForm()
    setShowProductForm(true)
  }

  // CLOSE PRODUCT FORM
  const closeProductForm = () => {
    resetProductForm()
    setShowProductForm(false)
  }

  // SAVE PRODUCT
  const saveProduct = async (e) => {
    e.preventDefault()

    const additionalImageUrls = productForm.additional_images
      .split('\n')
      .map(url => url.trim())
      .filter(Boolean)

    const {
      additional_images,
      ...productFields
    } = productForm

    const payload = {
      ...productFields,
      price: Number(productForm.price),
      stock_quantity: Number(productForm.stock_quantity),
      category_id: Number(productForm.category_id)
    }

    try {
      const response = await fetch(
        editingProduct
          ? `${PRODUCT_API}/${editingProduct.id}`
          : `${PRODUCT_API}/`,
        {
          method: editingProduct ? 'PUT' : 'POST',
          headers: {
            Authorization: `Bearer ${localStorage.getItem('vexora_token')}`,
            'Content-Type': 'application/json'
          },
          body: JSON.stringify(payload)
        }
      )

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Could not save product')
      }

      const productId = editingProduct
        ? editingProduct.id
        : data.product.id

      for (const imageUrl of additionalImageUrls) {
        const imageResponse = await fetch(
          `${PRODUCT_API}/${productId}/images`,
          {
            method: 'POST',
            headers: {
              Authorization: `Bearer ${localStorage.getItem('vexora_token')}`,
              'Content-Type': 'application/json'
            },
            body: JSON.stringify({
              image_url: imageUrl
            })
          }
        )

        const imageData = await imageResponse.json()

        if (!imageResponse.ok) {
          throw new Error(
            imageData.message || 'Could not save an additional image'
          )
        }
      }

      setMessage('Product and images saved successfully!')

      closeProductForm()

      await loadDashboard()

    } catch (err) {
      setMessage(err.message)
    }
  }

  // EDIT PRODUCT
  const startEditProduct = (item) => {
    setEditingProduct(item)

    setProductForm({
      name: item.name || '',
      description: item.description || '',
      price: String(item.price ?? ''),
      image_url: item.image_url || '',
      stock_quantity: String(item.stock_quantity ?? ''),
      sku: item.sku || '',
      additional_images: '',
      category_id: String(item.category_id ?? '')
    })

    setShowProductForm(true)
  }

  // DELETE PRODUCT
  const deleteProduct = async (id) => {
    const confirmed = window.confirm(
      'Are you sure you want to deactivate this product?'
    )

    if (!confirmed) return

    try {
      const response = await fetch(`${PRODUCT_API}/${id}`, {
        method: 'DELETE',
        headers: {
          Authorization: `Bearer ${localStorage.getItem('vexora_token')}`
        }
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.message || 'Could not deactivate product')
      }

      setMessage('Product deactivated successfully!')

      await loadDashboard()

    } catch (err) {
      setMessage(err.message)
    }
  }

  const tabs = ['Overview', 'Orders', 'Inventory', 'Customers']

  return (
    <div className="admin-layout">

      <aside className="admin-sidebar">
        <h2>VEXORA<span>.</span></h2>
        <p>ADMIN PANEL</p>

        {tabs.map(tab => (
          <button
            key={tab}
            className={activeTab === tab ? 'active' : ''}
            onClick={() => setActiveTab(tab)}
          >
            {tab}
          </button>
        ))}

        <button className="admin-back" onClick={onBack}>
          ← Back to Store
        </button>
      </aside>

      <section className="admin-main">

        <header className="admin-header">
          <div>
            <h1>{activeTab}</h1>
            <p>Manage your VEXORA store</p>
          </div>

          <button onClick={loadDashboard}>
            ↻ Refresh
          </button>
        </header>

        {message && (
          <div className="admin-message">
            {message}
            <button onClick={() => setMessage('')}>×</button>
          </div>
        )}

        {loading ? (
          <p className="admin-loading">Loading dashboard...</p>
        ) : error ? (
          <p className="admin-error">{error}</p>
        ) : (
          <>

            {/* OVERVIEW */}

            {activeTab === 'Overview' && (
              <>
                <div className="admin-stats">

                  <div>
                    <p>Total Revenue</p>
                    <h2>
                      ₹{Number(stats.total_revenue || 0).toLocaleString('en-IN')}
                    </h2>
                  </div>

                  <div>
                    <p>Total Orders</p>
                    <h2>{stats.total_orders || 0}</h2>
                  </div>

                  <div>
                    <p>Total Customers</p>
                    <h2>{stats.total_customers || 0}</h2>
                  </div>

                  <div>
                    <p>Total Products</p>
                    <h2>{stats.total_products || 0}</h2>
                  </div>

                </div>

                <div className="admin-panel">
                  <h2>Recent Orders</h2>

                  <OrderTable
                    orders={orders.slice(0, 5)}
                    updateOrder={updateOrder}
                  />
                </div>

                <div className="admin-panel">
                  <h2>Low Stock Alerts</h2>

                  {lowStock.length === 0 ? (
                    <p>All products have sufficient stock.</p>
                  ) : (
                    lowStock.map(item => (
                      <p key={item.id}>
                        {item.name} — {item.stock_quantity} left
                      </p>
                    ))
                  )}
                </div>
              </>
            )}

            {/* ORDERS */}

            {activeTab === 'Orders' && (
              <div className="admin-panel">
                <h2>All Orders ({orders.length})</h2>

                <OrderTable
                  orders={orders}
                  updateOrder={updateOrder}
                />
              </div>
            )}

            {/* INVENTORY */}

            {activeTab === 'Inventory' && (
              <div className="admin-panel">

                <div className="inventory-heading">
                  <h2>Product Inventory</h2>

                  <button
                    type="button"
                    className="admin-action"
                    onClick={openAddProductForm}
                  >
                    + Add Product
                  </button>
                </div>

                {/* ADD CATEGORY */}

                <form
                  className="product-form"
                  onSubmit={addCategory}
                >
                  <h3>Add New Category</h3>

                  <input
                    type="text"
                    placeholder="Category Name"
                    value={categoryForm.name}
                    onChange={e =>
                      setCategoryForm({
                        ...categoryForm,
                        name: e.target.value
                      })
                    }
                    required
                  />

                  <textarea
                    placeholder="Category Description"
                    value={categoryForm.description}
                    onChange={e =>
                      setCategoryForm({
                        ...categoryForm,
                        description: e.target.value
                      })
                    }
                  />

                  <div className="product-form-actions">
                    <button
                      type="submit"
                      className="admin-action"
                    >
                      + Add Category
                    </button>
                  </div>
                </form>

                {/* ADD / EDIT PRODUCT */}

                {showProductForm && (
                  <form
                    className="product-form"
                    onSubmit={saveProduct}
                  >

                    <h3>
                      {editingProduct ? 'Edit Product' : 'Add New Product'}
                    </h3>

                    <input
                      placeholder="Product Name"
                      value={productForm.name}
                      onChange={e =>
                        setProductForm({
                          ...productForm,
                          name: e.target.value
                        })
                      }
                      required
                    />

                    <textarea
                      placeholder="Product Description"
                      value={productForm.description}
                      onChange={e =>
                        setProductForm({
                          ...productForm,
                          description: e.target.value
                        })
                      }
                      required
                    />

                    <input
                      type="number"
                      placeholder="Price"
                      min="0.01"
                      step="0.01"
                      value={productForm.price}
                      onChange={e =>
                        setProductForm({
                          ...productForm,
                          price: e.target.value
                        })
                      }
                      required
                    />

                    <input
                      placeholder="Main Image URL"
                      value={productForm.image_url}
                      onChange={e =>
                        setProductForm({
                          ...productForm,
                          image_url: e.target.value
                        })
                      }
                    />

                    <textarea
                      placeholder="Additional Image URLs (one URL per line)"
                      value={productForm.additional_images}
                      onChange={e =>
                        setProductForm({
                          ...productForm,
                          additional_images: e.target.value
                        })
                      }
                    />

                    <input
                      type="number"
                      placeholder="Stock Quantity"
                      min="0"
                      value={productForm.stock_quantity}
                      onChange={e =>
                        setProductForm({
                          ...productForm,
                          stock_quantity: e.target.value
                        })
                      }
                      required
                    />

                    <input
                      placeholder="SKU"
                      value={productForm.sku}
                      onChange={e =>
                        setProductForm({
                          ...productForm,
                          sku: e.target.value
                        })
                      }
                      required
                    />

                    <select
                      value={productForm.category_id}
                      onChange={e =>
                        setProductForm({
                          ...productForm,
                          category_id: e.target.value
                        })
                      }
                      required
                    >
                      <option value="">Select Category</option>

                      {categories.map(category => (
                        <option
                          key={category.id}
                          value={category.id}
                        >
                          {category.name}
                        </option>
                      ))}
                    </select>

                    <div className="product-form-actions">

                      <button
                        type="submit"
                        className="admin-action"
                      >
                        {editingProduct ? 'Update Product' : 'Add Product'}
                      </button>

                      <button
                        type="button"
                        onClick={closeProductForm}
                      >
                        Cancel
                      </button>

                    </div>

                  </form>
                )}

                {/* INVENTORY TABLE */}

                <div className="admin-table-wrap">
                  <table>

                    <thead>
                      <tr>
                        <th>Product</th>
                        <th>SKU</th>
                        <th>Category</th>
                        <th>Price</th>
                        <th>Stock</th>
                        <th>Action</th>
                      </tr>
                    </thead>

                    <tbody>

                      {inventory.map(item => (
                        <tr key={item.id}>

                          <td>{item.name}</td>
                          <td>{item.sku}</td>
                          <td>{item.category}</td>

                          <td>
                            ₹{Number(item.price).toLocaleString('en-IN')}
                          </td>

                          <td>
                            <input
                              className="stock-input"
                              type="number"
                              min="0"
                              defaultValue={item.stock_quantity}
                              id={`stock-${item.id}`}
                            />
                          </td>

                          <td>
                            <div className="inventory-actions">

                              <button
                                type="button"
                                className="admin-action"
                                onClick={() =>
                                  updateStock(
                                    item.id,
                                    document.getElementById(
                                      `stock-${item.id}`
                                    ).value
                                  )
                                }
                              >
                                Save Stock
                              </button>

                              <button
                                type="button"
                                className="admin-action"
                                onClick={() => startEditProduct(item)}
                                disabled={!item.is_active}
                              >
                                Edit
                              </button>

                              {item.is_active ? (
                                <button
                                  type="button"
                                  className="admin-delete"
                                  onClick={() => deleteProduct(item.id)}
                                >
                                  Delete
                                </button>
                              ) : (
                                <span className="inactive-badge">
                                  Inactive
                                </span>
                              )}

                            </div>
                          </td>

                        </tr>
                      ))}

                    </tbody>

                  </table>
                </div>

              </div>
            )}

            {/* CUSTOMERS */}

            {activeTab === 'Customers' && (
              <div className="admin-panel">

                <h2>Registered Customers ({customers.length})</h2>

                <div className="admin-table-wrap">
                  <table>

                    <thead>
                      <tr>
                        <th>Name</th>
                        <th>Email</th>
                        <th>Phone</th>
                        <th>Verified</th>
                      </tr>
                    </thead>

                    <tbody>

                      {customers.map(customer => (
                        <tr key={customer.id}>
                          <td>{customer.full_name}</td>
                          <td>{customer.email}</td>
                          <td>{customer.phone || '—'}</td>
                          <td>
                            {customer.is_verified ? 'Yes' : 'No'}
                          </td>
                        </tr>
                      ))}

                    </tbody>

                  </table>
                </div>

              </div>
            )}

          </>
        )}

      </section>
    </div>
  )
}

// ORDER TABLE

function OrderTable({ orders, updateOrder }) {
  const nextStatuses = {
    pending: ['processing', 'cancelled'],
    processing: ['shipped', 'cancelled'],
    shipped: ['delivered']
  }

  return (
    <div className="admin-table-wrap">

      <table>

        <thead>
          <tr>
            <th>Order</th>
            <th>Customer</th>
            <th>Amount</th>
            <th>Payment</th>
            <th>Status</th>
            <th>Update</th>
          </tr>
        </thead>

        <tbody>

          {orders.map(order => (
            <tr key={order.id}>

              <td>#{order.id}</td>
              <td>{order.customer_name}</td>

              <td>
                ₹{Number(order.total_amount).toLocaleString('en-IN')}
              </td>

              <td>{order.payment_status}</td>
              <td>{order.status}</td>

              <td>
                <select
                  defaultValue=""
                  disabled={!nextStatuses[order.status]?.length}
                  onChange={e => {
                    if (e.target.value) {
                      updateOrder(order.id, e.target.value)
                      e.target.value = ''
                    }
                  }}
                >
                  <option value="">Change</option>

                  {(nextStatuses[order.status] || []).map(status => (
                    <option key={status} value={status}>
                      {status}
                    </option>
                  ))}

                </select>
              </td>

            </tr>
          ))}

        </tbody>

      </table>

    </div>
  )
}

export default AdminDashboard