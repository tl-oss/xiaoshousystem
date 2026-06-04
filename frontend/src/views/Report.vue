<template>
  <div>
    <h2 style="margin-bottom: 20px; color: #333;">📄 可视化报告</h2>

    <el-card style="margin-bottom: 20px;">
      <div slot="header" class="card-header">
        <span>📊 报告概览</span>
        <el-button type="primary" icon="el-icon-download" @click="exportReport" style="float: right;">导出报告</el-button>
      </div>
      
      <div class="report-summary">
        <el-row :gutter="20">
          <el-col :span="6">
            <div class="summary-item">
              <div class="summary-label">总销售额</div>
              <div class="summary-value primary">{{ formatMoney(reportData.total_sales) }} 元</div>
            </div>
          </el-col>
          <el-col :span="6">
            <div class="summary-item">
              <div class="summary-label">总销售数量</div>
              <div class="summary-value success">{{ formatNumber(reportData.total_quantity) }}</div>
            </div>
          </el-col>
          <el-col :span="6">
            <div class="summary-item">
              <div class="summary-label">报告生成时间</div>
              <div class="summary-value warning">{{ currentTime }}</div>
            </div>
          </el-col>
          <el-col :span="6">
            <div class="summary-item">
              <div class="summary-label">数据周期</div>
              <div class="summary-value info">2023.01 - 2024.12</div>
            </div>
          </el-col>
        </el-row>
      </div>
    </el-card>

    <el-row :gutter="20">
      <el-col :span="12">
        <el-card style="margin-bottom: 20px;">
          <div slot="header" class="card-header">
            <span>📈 月度销售趋势</span>
          </div>
          <div ref="trendChart" style="height: 300px;"></div>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card style="margin-bottom: 20px;">
          <div slot="header" class="card-header">
            <span>🏷️ 类别销售分布</span>
          </div>
          <div ref="categoryChart" style="height: 300px;"></div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20">
      <el-col :span="12">
        <el-card style="margin-bottom: 20px;">
          <div slot="header" class="card-header">
            <span>📍 地区销售 TOP 10</span>
          </div>
          <div ref="regionChart" style="height: 300px;"></div>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card style="margin-bottom: 20px;">
          <div slot="header" class="card-header">
            <span>📝 分析结论</span>
          </div>
          <div class="conclusion">
            <div class="conclusion-item">
              <span class="conclusion-icon">💡</span>
              <div>
                <strong>销售高峰</strong>
                <p>销售额呈现季节性波动明显，节假日期间销售额显著提升。</p>
              </div>
            </div>
            <div class="conclusion-item">
              <span class="conclusion-icon">🎯</span>
              <div>
                <strong>热门类别</strong>
                <p>畜牧类和粮食类产品销售额占比较高，是主要收入的主要来源。</p>
              </div>
            </div>
            <div class="conclusion-item">
              <span class="conclusion-icon">🌍</span>
              <div>
                <strong>重点区域</strong>
                <p>一线城市市场需求旺盛，建议加强市场投入。</p>
              </div>
            </div>
            <div class="conclusion-item">
              <span class="conclusion-icon">📊</span>
              <div>
                <strong>发展建议</strong>
                <p>建议优化供应链管理，降低成本，提高利润空间。</p>
              </div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-card style="margin-bottom: 20px;">
      <div slot="header" class="card-header">
        <span>📋 详细数据表格</span>
      </div>
      <el-tabs v-model="activeTab">
        <el-tab-pane label="类别销售明细" name="category">
          <el-table :data="reportData.by_category" border stripe style="width: 100%;">
            <el-table-column prop="product__category" label="类别" width="150"></el-table-column>
            <el-table-column prop="total" label="销售额（元）">
              <template slot-scope="scope">
                {{ formatMoney(scope.row.total) }}
              </template>
            </el-table-column>
            <el-table-column label="占比">
              <template slot-scope="scope">
                {{ ((scope.row.total / reportData.total_sales) * 100).toFixed(2) }}%
              </template>
            </el-table-column>
          </el-table>
        </el-tab-pane>
        <el-tab-pane label="地区销售明细" name="region">
          <el-table :data="reportData.by_region" border stripe style="width: 100%;">
            <el-table-column type="index" label="排名" width="60"></el-table-column>
            <el-table-column prop="region__name" label="地区" width="150"></el-table-column>
            <el-table-column prop="total" label="销售额（元）">
              <template slot-scope="scope">
                {{ formatMoney(scope.row.total) }}
              </template>
            </el-table-column>
          </el-table>
        </el-tab-pane>
      </el-tabs>
    </el-card>
  </div>
</template>

<script>
import * as echarts from 'echarts'

export default {
  name: 'Report',
  data() {
    return {
      activeTab: 'category',
      currentTime: '',
      reportData: {
        total_sales: 0,
        total_quantity: 0,
        by_category: [],
        by_region: [],
        by_month: []
      }
    }
  },
  mounted() {
    this.updateTime()
    this.loadReportData()
    setInterval(() => {
      this.updateTime()
    }, 1000)
  },
  methods: {
    updateTime() {
      const now = new Date()
      this.currentTime = now.toLocaleString('zh-CN')
    },
    formatMoney(value) {
      if (value >= 10000) {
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
    async loadReportData() {
      try {
        const res = await this.$http.get('/api/report-data/')
        this.reportData = res.data
        this.initTrendChart(res.data.by_month)
        this.initCategoryChart(res.data.by_category)
        this.initRegionChart(res.data.by_region)
      } catch (error) {
        console.error('加载报告数据失败', error)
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
          data: data.map(item => item.month),
          axisLabel: {
            rotate: 30,
            fontSize: 10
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
          type: 'line',
          smooth: true,
          areaStyle: {
            color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
              { offset: 0, color: 'rgba(76, 175, 80, 0.3)' },
              { offset: 1, color: 'rgba(76, 175, 80, 0.05)' }
            ])
          },
          lineStyle: {
            color: '#4CAF50'
          },
          itemStyle: {
            color: '#4CAF50'
          },
          data: data.map(item => item.total)
        }]
      }
      chart.setOption(option)
      window.addEventListener('resize', () => chart.resize())
    },
    initCategoryChart(data) {
      const chart = echarts.init(this.$refs.categoryChart)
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
            value: item.total
          })),
          color: colors,
          label: {
            show: true,
            formatter: '{b}\n{d}%'
          }
        }]
      }
      chart.setOption(option)
      window.addEventListener('resize', () => chart.resize())
    },
    initRegionChart(data) {
      const chart = echarts.init(this.$refs.regionChart)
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
          data: data.map(item => item.region__name).reverse()
        },
        series: [{
          name: '销售额',
          type: 'bar',
          itemStyle: {
            color: new echarts.graphic.LinearGradient(0, 0, 1, 0, [
              { offset: 0, color: '#667eea' },
              { offset: 1, color: '#764ba2' }
            ]),
            borderRadius: [0, 4, 4, 0]
          },
          data: data.map(item => item.total).reverse()
        }]
      }
      chart.setOption(option)
      window.addEventListener('resize', () => chart.resize())
    },
    exportReport() {
      this.$message.success('报告导出功能已触发！在实际项目中可集成导出PDF或Excel功能。')
    }
  }
}
</script>

<style scoped>
.card-header {
  font-weight: 600;
  color: #333;
}

.report-summary {
  padding: 10px 0;
}

.summary-item {
  text-align: center;
  padding: 20px;
  background: #f8f9fa;
  border-radius: 8px;
}

.summary-label {
  font-size: 14px;
  color: #666;
  margin-bottom: 8px;
}

.summary-value {
  font-size: 20px;
  font-weight: bold;
}

.summary-value.primary {
  color: #409EFF;
}

.summary-value.success {
  color: #67C23A;
}

.summary-value.warning {
  color: #E6A23C;
}

.summary-value.info {
  color: #909399;
}

.conclusion {
  padding: 10px 0;
}

.conclusion-item {
  display: flex;
  align-items: flex-start;
  margin-bottom: 15px;
  padding: 10px;
  background: #f8f9fa;
  border-radius: 6px;
}

.conclusion-icon {
  font-size: 24px;
  margin-right: 12px;
}

.conclusion-item strong {
  display: block;
  color: #333;
  margin-bottom: 4px;
}

.conclusion-item p {
  margin: 0;
  color: #666;
  font-size: 13px;
  line-height: 1.5;
}
</style>
