<template>
  <div>
    <h2 style="margin-bottom: 20px; color: #333;">🏷️ 类别销售分析</h2>

    <el-row :gutter="20" style="margin-bottom: 20px;">
      <el-col :span="8" v-for="(item, index) in categoryStats" :key="index">
        <el-card class="category-card" :style="getCategoryStyle(index)">
          <div class="category-content">
            <div class="category-icon">{{ getCategoryIcon(item.name) }}</div>
            <div class="category-info">
              <div class="category-name">{{ item.name }}</div>
              <div class="category-value">{{ formatMoney(item.value) }} 元</div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20">
      <el-col :span="12">
        <el-card>
          <div slot="header" class="card-header">
            <span>各类别销售额</span>
          </div>
          <div ref="categoryBarChart" style="height: 400px;"></div>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <div slot="header" class="card-header">
            <span>类别销售额占比</span>
          </div>
          <div ref="categoryPieChart" style="height: 400px;"></div>
        </el-card>
      </el-col>
    </el-row>

    <el-card style="margin-top: 20px;">
      <div slot="header" class="card-header">
        <span>类别销售明细</span>
      </div>
      <el-table :data="categoryData" border stripe style="width: 100%;">
        <el-table-column type="index" label="排名" width="60"></el-table-column>
        <el-table-column prop="product__category" label="类别" width="120">
          <template slot-scope="scope">
            <span style="display: flex; align-items: center;">
              <span style="margin-right: 8px;">{{ getCategoryIcon(scope.row.product__category) }}</span>
              {{ scope.row.product__category }}
            </span>
          </template>
        </el-table-column>
        <el-table-column prop="total_amount" label="销售总额（元）" width="150">
          <template slot-scope="scope">
            {{ formatMoney(scope.row.total_amount) }}
          </template>
        </el-table-column>
        <el-table-column prop="total_quantity" label="销售数量" width="150">
          <template slot-scope="scope">
            {{ formatNumber(scope.row.total_quantity) }}
          </template>
        </el-table-column>
        <el-table-column label="占比" width="100">
          <template slot-scope="scope">
            {{ ((scope.row.total_amount / totalSales) * 100).toFixed(2) }}%
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script>
import * as echarts from 'echarts'

export default {
  name: 'Category',
  data() {
    return {
      categoryData: [],
      categoryStats: [],
      totalSales: 0
    }
  },
  mounted() {
    this.loadCategoryData()
  },
  methods: {
    formatMoney(value) {
      return value.toLocaleString()
    },
    formatNumber(value) {
      return value.toLocaleString()
    },
    getCategoryIcon(category) {
      const icons = {
        '蔬菜': '🥬',
        '水果': '🍎',
        '粮食': '🌾',
        '畜牧': '🥩',
        '水产': '🐟',
        '其他': '📦'
      }
      return icons[category] || '📦'
    },
    getCategoryStyle(index) {
      const colors = [
        'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
        'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)',
        'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)',
        'linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)',
        'linear-gradient(135deg, #fa709a 0%, #fee140 100%)',
        'linear-gradient(135deg, #a8edea 0%, #fed6e3 100%)'
      ]
      return `background: ${colors[index % colors.length]}; color: white; border: none;`
    },
    async loadCategoryData() {
      try {
        const res = await this.$http.get('/api/sales-by-category/')
        this.categoryData = res.data
        this.totalSales = res.data.reduce((sum, item) => sum + item.total_amount, 0)
        this.categoryStats = res.data.map(item => ({
          name: item.product__category,
          value: item.total_amount
        }))
        this.initCategoryBarChart(res.data)
        this.initCategoryPieChart(res.data)
      } catch (error) {
        console.error('加载类别数据失败', error)
      }
    },
    initCategoryBarChart(data) {
      const chart = echarts.init(this.$refs.categoryBarChart)
      const colors = ['#5470c6', '#91cc75', '#fac858', '#ee6666', '#73c0de', '#3ba272']
      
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
          data: data.map(item => item.product__category),
          axisLabel: {
            fontSize: 14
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
          barWidth: '50%',
          itemStyle: {
            borderRadius: [8, 8, 0, 0]
          },
          data: data.map((item, index) => ({
            value: item.total_amount,
            itemStyle: {
              color: colors[index % colors.length]
            }
          }))
        }]
      }
      chart.setOption(option)
      window.addEventListener('resize', () => chart.resize())
    },
    initCategoryPieChart(data) {
      const chart = echarts.init(this.$refs.categoryPieChart)
      const colors = ['#5470c6', '#91cc75', '#fac858', '#ee6666', '#73c0de', '#3ba272']
      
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
          center: ['40%', '50%'],
          data: data.map(item => ({
            name: item.product__category,
            value: item.total_amount
          })),
          color: colors,
          label: {
            show: true,
            formatter: '{b}\n{d}%'
          },
          emphasis: {
            itemStyle: {
              shadowBlur: 10,
              shadowOffsetX: 0,
              shadowColor: 'rgba(0, 0, 0, 0.5)'
            }
          }
        }]
      }
      chart.setOption(option)
      window.addEventListener('resize', () => chart.resize())
    }
  }
}
</script>

<style scoped>
.card-header {
  font-weight: 600;
  color: #333;
}

.category-card >>> .el-card__body {
  padding: 20px;
}

.category-content {
  display: flex;
  align-items: center;
}

.category-icon {
  font-size: 40px;
  margin-right: 15px;
}

.category-info {
  flex: 1;
}

.category-name {
  font-size: 16px;
  opacity: 0.9;
  margin-bottom: 5px;
}

.category-value {
  font-size: 24px;
  font-weight: bold;
}
</style>
