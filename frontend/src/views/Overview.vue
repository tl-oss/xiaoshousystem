<template>
  <div>
    <h2 style="margin-bottom: 20px; color: #333;">📊 数据总览</h2>
    
    <el-row :gutter="20" style="margin-bottom: 20px;">
      <el-col :span="6">
        <el-card class="stat-card" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);">
          <div class="stat-content">
            <div class="stat-icon">💰</div>
            <div class="stat-info">
              <div class="stat-value">{{ formatMoney(stats.total_sales) }}</div>
              <div class="stat-label">总销售额（元）</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">
          <div class="stat-content">
            <div class="stat-icon">📦</div>
            <div class="stat-info">
              <div class="stat-value">{{ formatNumber(stats.total_quantity) }}</div>
              <div class="stat-label">总销售量</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);">
          <div class="stat-content">
            <div class="stat-icon">🍎</div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.total_products }}</div>
              <div class="stat-label">产品种类</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card" style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);">
          <div class="stat-content">
            <div class="stat-icon">📍</div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.total_regions }}</div>
              <div class="stat-label">销售地区</div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20">
      <el-col :span="12">
        <el-card>
          <div slot="header" class="card-header">
            <span>各类别销售额占比</span>
          </div>
          <div ref="categoryPieChart" style="height: 350px;"></div>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <div slot="header" class="card-header">
            <span>销售趋势（月度）</span>
          </div>
          <div ref="trendChart" style="height: 350px;"></div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px;">
      <el-col :span="12">
        <el-card>
          <div slot="header" class="card-header">
            <span>热销产品 TOP 10</span>
          </div>
          <div ref="topProductsChart" style="height: 350px;"></div>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <div slot="header" class="card-header">
            <span>各地区销售额</span>
          </div>
          <div ref="regionBarChart" style="height: 350px;"></div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script>
import * as echarts from 'echarts'

export default {
  name: 'Overview',
  data() {
    return {
      stats: {
        total_sales: 0,
        total_quantity: 0,
        total_products: 0,
        total_regions: 0,
        total_records: 0
      }
    }
  },
  mounted() {
    this.loadStats()
    this.loadCategoryData()
    this.loadTrendData()
    this.loadTopProducts()
    this.loadRegionData()
  },
  methods: {
    formatMoney(value) {
      if (value >= 100000000) {
        return (value / 100000000).toFixed(2) + '亿'
      } else if (value >= 10000) {
        return (value / 10000).toFixed(2) + '万'
      }
      return value.toLocaleString()
    },
    formatNumber(value) {
      if (value >= 10000) {
        return (value / 10000).toFixed(2) + '万'
      }
      return value.toLocaleString()
    },
    async loadStats() {
      try {
        const res = await this.$http.get('/api/overview/')
        this.stats = res.data
      } catch (error) {
        console.error('加载统计数据失败', error)
      }
    },
    async loadCategoryData() {
      try {
        const res = await this.$http.get('/api/sales-by-category/')
        this.initCategoryPieChart(res.data)
      } catch (error) {
        console.error('加载类别数据失败', error)
      }
    },
    initCategoryPieChart(data) {
      const chart = echarts.init(this.$refs.categoryPieChart)
      const option = {
        tooltip: {
          trigger: 'item',
          formatter: '{b}: {c}元 ({d}%)'
        },
        legend: {
          orient: 'vertical',
          right: 10,
          top: 'center'
        },
        series: [{
          type: 'pie',
          radius: ['40%', '70%'],
          avoidLabelOverlap: false,
          itemStyle: {
            borderRadius: 10,
            borderColor: '#fff',
            borderWidth: 2
          },
          label: {
            show: false,
            position: 'center'
          },
          emphasis: {
            label: {
              show: true,
              fontSize: 20,
              fontWeight: 'bold'
            }
          },
          labelLine: {
            show: false
          },
          data: data.map(item => ({
            name: item.product__category,
            value: item.total_amount
          }))
        }]
      }
      chart.setOption(option)
      window.addEventListener('resize', () => chart.resize())
    },
    async loadTrendData() {
      try {
        const res = await this.$http.get('/api/sales-by-month/')
        this.initTrendChart(res.data)
      } catch (error) {
        console.error('加载趋势数据失败', error)
      }
    },
    initTrendChart(data) {
      const chart = echarts.init(this.$refs.trendChart)
      const option = {
        tooltip: {
          trigger: 'axis'
        },
        grid: {
          left: '3%',
          right: '4%',
          bottom: '3%',
          containLabel: true
        },
        xAxis: {
          type: 'category',
          boundaryGap: false,
          data: data.map(item => item.month)
        },
        yAxis: {
          type: 'value',
          axisLabel: {
            formatter: '{value} 元'
          }
        },
        series: [{
          name: '销售额',
          type: 'line',
          smooth: true,
          areaStyle: {
            color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
              { offset: 0, color: 'rgba(79, 172, 254, 0.3)' },
              { offset: 1, color: 'rgba(79, 172, 254, 0.05)' }
            ])
          },
          lineStyle: {
            color: '#4facfe',
            width: 3
          },
          itemStyle: {
            color: '#4facfe'
          },
          data: data.map(item => item.total_amount)
        }]
      }
      chart.setOption(option)
      window.addEventListener('resize', () => chart.resize())
    },
    async loadTopProducts() {
      try {
        const res = await this.$http.get('/api/top-products/?top=10')
        this.initTopProductsChart(res.data)
      } catch (error) {
        console.error('加载热销产品数据失败', error)
      }
    },
    initTopProductsChart(data) {
      const chart = echarts.init(this.$refs.topProductsChart)
      const option = {
        tooltip: {
          trigger: 'axis',
          axisPointer: {
            type: 'shadow'
          }
        },
        grid: {
          left: '3%',
          right: '4%',
          bottom: '3%',
          containLabel: true
        },
        xAxis: {
          type: 'value',
          axisLabel: {
            formatter: '{value} 元'
          }
        },
        yAxis: {
          type: 'category',
          data: data.map(item => item.product__name).reverse()
        },
        series: [{
          name: '销售额',
          type: 'bar',
          barWidth: '60%',
          itemStyle: {
            color: new echarts.graphic.LinearGradient(0, 0, 1, 0, [
              { offset: 0, color: '#667eea' },
              { offset: 1, color: '#764ba2' }
            ]),
            borderRadius: [0, 4, 4, 0]
          },
          data: data.map(item => item.total_amount).reverse()
        }]
      }
      chart.setOption(option)
      window.addEventListener('resize', () => chart.resize())
    },
    async loadRegionData() {
      try {
        const res = await this.$http.get('/api/sales-by-region/')
        this.initRegionBarChart(res.data)
      } catch (error) {
        console.error('加载地区数据失败', error)
      }
    },
    initRegionBarChart(data) {
      const chart = echarts.init(this.$refs.regionBarChart)
      const option = {
        tooltip: {
          trigger: 'axis',
          axisPointer: {
            type: 'shadow'
          }
        },
        grid: {
          left: '3%',
          right: '4%',
          bottom: '3%',
          containLabel: true
        },
        xAxis: {
          type: 'category',
          data: data.map(item => item.region__name),
          axisLabel: {
            rotate: 30,
            interval: 0
          }
        },
        yAxis: {
          type: 'value',
          axisLabel: {
            formatter: '{value} 元'
          }
        },
        series: [{
          name: '销售额',
          type: 'bar',
          barWidth: '60%',
          itemStyle: {
            color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
              { offset: 0, color: '#43e97b' },
              { offset: 1, color: '#38f9d7' }
            ]),
            borderRadius: [4, 4, 0, 0]
          },
          data: data.map(item => item.total_amount)
        }]
      }
      chart.setOption(option)
      window.addEventListener('resize', () => chart.resize())
    }
  }
}
</script>

<style scoped>
.stat-card {
  color: white;
  border: none;
  border-radius: 12px;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
}

.stat-card >>> .el-card__body {
  padding: 20px;
}

.stat-content {
  display: flex;
  align-items: center;
}

.stat-icon {
  font-size: 40px;
  margin-right: 15px;
}

.stat-info {
  flex: 1;
}

.stat-value {
  font-size: 28px;
  font-weight: bold;
  margin-bottom: 5px;
}

.stat-label {
  font-size: 14px;
  opacity: 0.9;
}

.card-header {
  font-weight: 600;
  color: #333;
}
</style>
