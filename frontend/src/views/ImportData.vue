<template>
  <div>
    <h2 style="margin-bottom: 20px; color: #333;">📥 数据导入</h2>

    <el-row :gutter="20">
      <el-col :span="12">
        <el-card>
          <div slot="header" class="card-header">
            <span>Excel 数据导入</span>
          </div>
          <el-upload
            class="upload-demo"
            drag
            action="/api/import-data/"
            :auto-upload="false"
            :on-change="handleFileChange"
            :file-list="fileList"
            accept=".xlsx,.xls,.csv"
          >
            <i class="el-icon-upload"></i>
            <div class="el-upload__text">将文件拖到此处，或<em>点击上传</em></div>
            <div class="el-upload__tip" slot="tip">只能上传 xlsx/xls/csv 文件</div>
          </el-upload>
          <div style="margin-top: 20px;">
            <el-button type="primary" @click="uploadData" :loading="uploading">开始导入</el-button>
            <el-button @click="downloadTemplate">下载模板</el-button>
          </div>
        </el-card>
      </el-col>

      <el-col :span="12">
        <el-card>
          <div slot="header" class="card-header">
            <span>手动录入数据</span>
          </div>
          <el-form :model="form" label-width="100px">
            <el-form-item label="产品名称">
              <el-input v-model="form.product_name" placeholder="请输入产品名称"></el-input>
            </el-form-item>
            <el-form-item label="产品类别">
              <el-select v-model="form.category" placeholder="请选择产品类别" style="width: 100%;">
                <el-option label="蔬菜" value="蔬菜"></el-option>
                <el-option label="水果" value="水果"></el-option>
                <el-option label="粮食" value="粮食"></el-option>
                <el-option label="畜牧" value="畜牧"></el-option>
                <el-option label="水产" value="水产"></el-option>
                <el-option label="其他" value="其他"></el-option>
              </el-select>
            </el-form-item>
            <el-form-item label="销售地区">
              <el-input v-model="form.region_name" placeholder="请输入销售地区"></el-input>
            </el-form-item>
            <el-form-item label="销售日期">
              <el-date-picker
                v-model="form.sale_date"
                type="date"
                placeholder="选择日期"
                style="width: 100%;">
              </el-date-picker>
            </el-form-item>
            <el-form-item label="销售数量">
              <el-input-number v-model="form.quantity" :min="0" placeholder="请输入销售数量"></el-input-number>
            </el-form-item>
            <el-form-item label="单价">
              <el-input-number v-model="form.unit_price" :min="0" :precision="2" placeholder="请输入单价"></el-input-number>
            </el-form-item>
            <el-form-item>
              <el-button type="primary" @click="addRecord" :loading="adding">添加记录</el-button>
              <el-button @click="resetForm">重置</el-button>
            </el-form-item>
          </el-form>
        </el-card>
      </el-col>
    </el-row>

    <el-card style="margin-top: 20px;">
      <div slot="header" class="card-header">
        <span>📋 导入说明</span>
      </div>
      <div class="instructions">
        <h4>Excel 导入格式说明：</h4>
        <p>Excel 文件应包含以下列：</p>
        <ul>
          <li><strong>产品名称</strong> - 农产品的名称</li>
          <li><strong>产品类别</strong> - 蔬菜/水果/粮食/畜牧/水产/其他</li>
          <li><strong>销售地区</strong> - 销售城市名称</li>
          <li><strong>省份</strong> - 省份名称</li>
          <li><strong>销售日期</strong> - 格式：YYYY-MM-DD</li>
          <li><strong>销售数量</strong> - 数字格式</li>
          <li><strong>单价</strong> - 数字格式，保留两位小数</li>
          <li><strong>客户类型</strong> - 批发/零售/团购/电商（可选）</li>
        </ul>
        <el-alert
          title="注意事项"
          type="info"
          :closable="false"
          style="margin-top: 15px;"
        >
          <ul style="margin: 0; padding-left: 20px;">
            <li>确保日期格式必须正确，否则可能导致导入失败</li>
            <li>数量和单价必须为数字</li>
            <li>产品类别必须为系统会自动创建不存在的产品和地区</li>
            <li>建议每次导入数据前请备份现有数据</li>
          </ul>
        </el-alert>
      </div>
    </el-card>
  </div>
</template>

<script>
export default {
  name: 'ImportData',
  data() {
    return {
      fileList: [],
      uploading: false,
      adding: false,
      form: {
        product_name: '',
        category: '',
        region_name: '',
        province: '',
        sale_date: '',
        quantity: 0,
        unit_price: 0,
        customer_type: '批发'
      }
    }
  },
  methods: {
    handleFileChange(file) {
      this.fileList = [file]
    },
    async uploadData() {
      if (this.fileList.length === 0) {
        this.$message.warning('请先选择文件')
        return
      }
      this.uploading = true
      
      const formData = new FormData()
      formData.append('file', this.fileList[0].raw)
      
      try {
        await this.$http.post('/api/import-data/', formData, {
          headers: {
            'Content-Type': 'multipart/form-data'
          }
        })
        this.$message.success('数据导入成功！')
        this.fileList = []
      } catch (error) {
        this.$message.error('导入失败：' + error.message)
      } finally {
        this.uploading = false
      }
    },
    downloadTemplate() {
      this.$message.info('模板下载功能已触发！实际项目中可提供Excel模板下载')
    },
    async addRecord() {
      if (!this.form.product_name || !this.form.region_name || !this.form.sale_date) {
        this.$message.warning('请填写完整信息')
        return
      }
      if (!this.form.category) {
        this.$message.warning('请选择产品类别')
        return
      }
      if (this.form.quantity <= 0 || this.form.unit_price <= 0) {
        this.$message.warning('销售数量和单价必须大于0')
        return
      }
      
      this.adding = true

      const dateObj = this.form.sale_date
      const year = dateObj.getFullYear()
      const month = String(dateObj.getMonth() + 1).padStart(2, '0')
      const day = String(dateObj.getDate()).padStart(2, '0')
      const formattedDate = `${year}-${month}-${day}`
      
      const payload = {
        product_name: this.form.product_name,
        category: this.form.category,
        region_name: this.form.region_name,
        province: this.form.province || '未知',
        sale_date: formattedDate,
        quantity: this.form.quantity,
        unit_price: this.form.unit_price,
        customer_type: this.form.customer_type || '批发'
      }
      
      try {
        await this.$http.post('/api/import-data/', {
          data: [payload]
        })
        this.$message.success('记录添加成功！')
        this.resetForm()
      } catch (error) {
        const msg = error.response && error.response.data && error.response.data.error
          ? error.response.data.error
          : error.message
        this.$message.error('添加失败：' + msg)
      } finally {
        this.adding = false
      }
    },
    resetForm() {
      this.form = {
        product_name: '',
        category: '',
        region_name: '',
        province: '',
        sale_date: '',
        quantity: 0,
        unit_price: 0,
        customer_type: '批发'
      }
    }
  }
}
</script>

<style scoped>
.card-header {
  font-weight: 600;
  color: #333;
}

.upload-demo {
  margin-bottom: 20px;
}

.instructions {
  padding: 10px 0;
  line-height: 1.8;
}

.instructions h4 {
  margin: 0 0 10px 0;
  color: #333;
}

.instructions ul {
  margin: 10px 0;
  padding-left: 20px;
}

.instructions li {
  margin: 5px 0;
  color: #666;
}
</style>
